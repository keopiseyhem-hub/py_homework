from geopy.geocoders import Nominatim
from rich import print
import requests

city=input("Enter Your City Name:")

geo=Nominatim(user_agent="My_app")
location=geo.geocode(city)
if location:
    latitude=location.latitude
    longitude=location.longitude
    print(f"City:{city} coordinates: Latitude:{latitude},Longitude:{longitude}")
else:
    print("City not fount.")

print("[red]Weather[/red]") 
url=f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true"
response=requests.get(url)

if response.status_code==200:
    print("Data fetched successfully")

    data=response.json()
    temperature=data['current_weather']['temperature']

    print("Current temperature is ",temperature)
else:
    print("Data fetched failed")