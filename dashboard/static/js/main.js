// dashboard/static/js/main.js
document.addEventListener('DOMContentLoaded', () => {
    const toggles = document.querySelectorAll('.actuator-toggle');

    toggles.forEach(toggle => {
        toggle.addEventListener('change', () => {
            const actuator = toggle.id;
            const status = toggle.checked;

            fetch('/dashboard/toggle-actuator/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': getCookie('csrftoken')
                },
                body: JSON.stringify({ actuator, status })
            })
            .then(res => res.json())
            .then(data => console.log(data))
            .catch(err => console.error(err));
        });
    });

    // Helper to get CSRF token
    function getCookie(name) {
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }
});