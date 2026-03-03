import torch
import torchvision.transforms as transforms
from torchvision import models
from PIL import Image
import os

# Load pretrained ResNet18 safely
model = models.resnet18(weights="IMAGENET1K_V1")
model.eval()

# Your greenhouse disease classes
CLASS_NAMES = [
    "Healthy Leaf",
    "Early Blight",
    "Late Blight",
    "Leaf Spot",
    "Powdery Mildew"
]

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
])

def is_leaf(image_path):
    image = Image.open(image_path).convert("RGB")
    pixels = list(image.getdata())

    green_pixels = 0
    for r, g, b in pixels:
        if g > r and g > b:
            green_pixels += 1

    green_ratio = green_pixels / len(pixels)
    return green_ratio > 0.15


def predict_disease(image_path):
    image = Image.open(image_path).convert("RGB")
    img_tensor = transform(image).unsqueeze(0)

    with torch.no_grad():
        outputs = model(img_tensor)
        probabilities = torch.nn.functional.softmax(outputs[0], dim=0)

    predicted_index = torch.argmax(probabilities).item()
    confidence = float(probabilities[predicted_index]) * 100

    disease_name = CLASS_NAMES[predicted_index % len(CLASS_NAMES)]

    return disease_name, round(confidence, 2)