from django.shortcuts import render
import requests

api_key = "fac996975194e8e45bc0c882da1e57cd"

def index(request):
    data = {}
    error = None

    if request.method == "POST":
        city = request.POST.get('city')

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        response = requests.get(url)
        weather = response.json()

        if str(weather.get("cod")) == "200":
            data = {
                "city": city,
                "temperature": weather["main"]["temp"],
                "humidity": weather["main"]["humidity"],
                "wind": weather["wind"]["speed"],
                "description": weather["weather"][0]["description"]
            }
        else:
            error = "City not found. Please enter a valid city."

    return render(request, "index.html", {"data": data, "error": error})