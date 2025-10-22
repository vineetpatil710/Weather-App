import  requests , json ,pyttsx3

engine = pyttsx3.init()
link = "https://api.openweathermap.org/data/2.5/weather?"
city = input("Enter city :: ")
api_key = "f7d030acbe0a962b7a6c0db1233847ee"
url = link + "q=" + city + "&appid=" + api_key
data = requests.get(url)

if data.status_code == 200:
    data = data.json()
    main = data['main']
    temp = main['temp']
    humidity = main['humidity']
    pressure = main["pressure"]
    wind = data['wind']
    speed = wind['speed']
    clouds = data['clouds']

    print(f'{city} Temperature is ::',temp)
    speaker = (f'{city} Temperature is  ',temp)
    engine.say(speaker)
    engine.runAndWait()
    print(f'{city} Humidity is ::', humidity)
    speaker = (f'{city} Humidity is  ', humidity)
    engine.say(speaker)
    engine.runAndWait()  
    print(f'{city} Pressure is ::', pressure)
    speaker = (f'{city} Pressure is  ', pressure)
    engine.say(speaker)
    engine.runAndWait()
    print(f'{city} wind speed is ::', speed)
    speaker = (f'{city} wind speed is  ', speed)
    engine.say(speaker)
    engine.runAndWait()
    print(f'{city} clouds on is ::', clouds)
    speaker = (f'{city} clouds on is  ', clouds)
    engine.say(speaker)
    engine.runAndWait()


else:
    print("Error in the HTTP request")
