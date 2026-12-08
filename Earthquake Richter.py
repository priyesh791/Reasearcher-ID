
# Mumbai Air Quality index
Area = input("enter area")
Aqi = int(input("enter aqi (e.g 100,250)"))

print("n/ Air Quality index",Area.strip().title())
if Aqi >300:
    print("Hazardous/severe Avoid all outdoor activities")
elif 200 < Aqi <= 300:
    print("Very unhealthy!/wear an N95 mask outside activities")
elif 100 < Aqi <= 200:
    print("Moderate/poor!")
else:
    print("Good air quality!/safe for outdoor activities ")       