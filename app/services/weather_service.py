import random

def get_weather(location="Ludhiana, Punjab"):
    """
    Mock weather service to provide contextual agriculture advice.
    """
    conditions = [
        {"temp": "28°C", "humidity": "65%", "desc": "Sunny", "advice": "Ideal for tomato harvesting. Ensure proper hydration."},
        {"temp": "22°C", "humidity": "85%", "desc": "Humid/Rainy", "advice": "High risk of fungal diseases. Avoid watering from above."},
        {"temp": "15°C", "humidity": "40%", "desc": "Cool/Dry", "advice": "Monitor for frost damage on young potato sprouts."},
        {"temp": "32°C", "humidity": "50%", "desc": "Heatwave", "advice": "Apply mulch to retain soil moisture. Provide temporary shade if possible."}
    ]
    weather = random.choice(conditions)
    weather['location'] = location
    return weather
