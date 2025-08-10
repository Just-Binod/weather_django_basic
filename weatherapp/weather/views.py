# from django.shortcuts import render
# import json
# import requests
# # Create your views here.
# def weather(request):
#     if request.method=='POST':
#         city=request.POST['city']
#         source = "https://api.openweathermap.org/data/2.5/weather?q={}&appid=4dcfb7d97f566dc3b55f7c380f22fc9a&units=imperial"
#         list_of_data= requests.get(source.format(city)).json()

#     return render(request,'')


from django.shortcuts import render
import requests
import json
def weather(request):
    data = {}
    if request.method == 'POST':
        city = request.POST['city']
        source = "http://api.openweathermap.org/data/2.5/weather?q={}&units=imperial&appid=2ffed89c14ec6fa6f7fa8e3f475d84cd"
        list_of_data = requests.get(source.format(city)).json()

        data = {
            "country_code": str(list_of_data['sys']['country']),
            "coordinate": str(list_of_data['coord']['lon']) + ' , ' + str(list_of_data['coord']['lat']),
            "temp": round((list_of_data['main']['temp'] - 32) * 5.0/9.0, 2),  # Convert °F to °C
            "humidity": str(list_of_data['main']['humidity']),
            "city": city
        }
    return render(request, 'weather.html', data)
