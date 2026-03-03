import json

from django.http import JsonResponse
from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt

from .models import SensorData, ControlSettings, ActuatorStatus

# -------------------------------
# Guest Landing Page
# -------------------------------
def landing(request):
    if request.user.is_authenticated:
        return redirect('home')
    return render(request, 'dashboard/landing.html')


# -------------------------------
# User Registration
# -------------------------------
def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        password2 = request.POST['password2']

        # Password match check
        if password != password2:
            return render(request, 'dashboard/register.html', {'error': "Passwords do not match"})

        # Username uniqueness
        if User.objects.filter(username=username).exists():
            return render(request, 'dashboard/register.html', {'error': "Username already taken"})

        # Email uniqueness
        if User.objects.filter(email=email).exists():
            return render(request, 'dashboard/register.html', {'error': "Email already registered"})

        # Create the user
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        # return render(request, 'dashboard/register.html', {'success': "Account created successfully! You can now login."})
        return redirect('login')

    return render(request, 'dashboard/register.html')


# -------------------------------
# User Login
# -------------------------------
def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'dashboard/login.html', {'error': 'Invalid username or password'})

    return render(request, 'dashboard/login.html')


# -------------------------------
# User Logout
# -------------------------------
def logout_view(request):
    logout(request)
    return redirect('landing')


# -------------------------------
# Dashboard Home (requires login)
# -------------------------------
@login_required(login_url='login')
def index(request):
    data = SensorData.objects.last()
    actuators = ActuatorStatus.objects.last()
    return render(request, 'dashboard/index.html', {'data': data, 'actuators': actuators})


# -------------------------------
# Environment Page
# -------------------------------
@login_required(login_url='login')
def environment(request):
    sensor_history = SensorData.objects.all().order_by('-created_at')[:50]  # last 50 readings
    return render(request, 'dashboard/environment.html', {'sensor_history': sensor_history})


# -------------------------------
# Irrigation Page
# -------------------------------
@login_required(login_url='login')
def irrigation(request):
    actuators = ActuatorStatus.objects.last()
    return render(request, 'dashboard/irrigation.html', {'actuators': actuators})


# -------------------------------
# Lighting Page
# -------------------------------
@login_required(login_url='login')
def lighting(request):
    actuators = ActuatorStatus.objects.last()
    return render(request, 'dashboard/lighting.html', {'actuators': actuators})


# -------------------------------
# Fertilizer Page
# -------------------------------
@login_required(login_url='login')
def fertilizer(request):
    actuators = ActuatorStatus.objects.last()
    return render(request, 'dashboard/fertilizer.html', {'actuators': actuators})


# -------------------------------
# Alerts Page
# -------------------------------
@login_required(login_url='login')
def alerts(request):
    # Placeholder for SMS or system alerts
    return render(request, 'dashboard/alerts.html')


# -------------------------------
# Control Settings Page
# -------------------------------
@login_required(login_url='login')
def settings(request):
    settings = ControlSettings.objects.first()
    return render(request, 'dashboard/settings.html', {'settings': settings})

@login_required(login_url='login')
@csrf_exempt
def toggle_actuator(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        actuator = data.get('actuator')
        status = data.get('status')

        actuators = ActuatorStatus.objects.last()
        if not actuators:
            actuators = ActuatorStatus.objects.create()

        # Update the specific actuator
        if actuator == 'waterPump':
            actuators.water_pump = status
        elif actuator == 'mistSprayer':
            actuators.mist_sprayer = status
        elif actuator == 'coolingFan':
            actuators.cooling_fan = status
        elif actuator == 'growLight':
            actuators.grow_light = status
        elif actuator == 'fertilizerPump':
            actuators.fertilizer_pump = status

        actuators.save()
        return JsonResponse({'message': f'{actuator} set to {status}'})
        return JsonResponse({'message': f'{actuator} set to {status}'})

    return JsonResponse({'error': 'Invalid request'}, status=400)

@login_required(login_url='login')
def disease_view(request):
    prediction = None
    recommendation = None

    if request.method == 'POST':
        image = request.FILES.get('leaf_image')

        # Simulated AI Prediction (Replace with ML model)
        prediction = "Tomato Early Blight"
        recommendation = "Apply copper-based fungicide and improve air circulation."

    return render(request, 'dashboard/disease.html', {
        'prediction': prediction,
        'recommendation': recommendation
    })

from .models import DiseaseRecord
from .ai_model import predict_disease, is_leaf
@login_required
def disease_scan(request):
    if request.method == "POST":

        image = request.FILES.get('image')

        if not image:
            return JsonResponse({"error": "Please upload an image."}, status=400)

        temp = request.POST.get("temperature")
        humidity = request.POST.get("humidity")

        record = DiseaseRecord.objects.create(
            user=request.user,
            image=image
        )

        image_path = record.image.path

        if not is_leaf(image_path):
            record.delete()
            return JsonResponse({
                "error": "No leaf detected. Please upload a clear leaf image."
            }, status=400)

        result = predict_disease(image_path)

        record.disease_name = result["class"]
        record.severity_percentage = result["confidence"]
        record.temperature = temp
        record.humidity = humidity
        record.save()

        return JsonResponse(result)


@login_required
def disease_history(request):
    records = DiseaseRecord.objects.filter(user=request.user)

    data = [{
        "date": r.created_at.strftime("%Y-%m-%d"),
        "severity": r.severity_percentage
    } for r in records]

    return JsonResponse(data, safe=False)

