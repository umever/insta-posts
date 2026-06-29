from geopy.geocoders import Nominatim
import folium
locator = Nominatim(user_agent="myGeocoder")
location = locator.geocode("Taj Mahal,Agra,Uttar Pradesh , India")

print(location.address)
print("Latitude = {}, Longitude = {}".format(location.latitude, location.longitude))
m=folium.Map(location=[location.latitude, location.longitude])
m