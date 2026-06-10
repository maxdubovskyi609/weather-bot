import requests

api_key = "1e7e9af03f5067fac3827b42da020d25"
def advice(temp):
    if temp < 0:
        return "Дуже холодно"
    elif  temp < 15:
        return "Одягни куртку"
    elif temp < 25:
        return "Комфортна погода"
    else:
        return "Спекотно"


    
while True:
    print("1 - подивитись погоду")
    print("2 - подивитись історію")
    choice = input()
    if choice == "1":
        while True:
            city = input("Введи місто: ")
            url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric&lang=ua"
            response = requests.get(url)
            data = response.json()
            if data["cod"] == 200:
                print(f"Місто: {city.title()}")
                print(f"Температура: {data['main']['temp']}")
                print(f"Опис: {data['weather'][0]['description']}")
                print(f"Вологість: {data['main']['humidity']}%")
                print(advice(data['main']['temp']))
                with open('history.txt', "a", encoding="utf-8") as file:
                    file.write(f"{city.title()} | {data['main']['temp']} | {data['weather'][0]['description']}\n")
                break
            else:
                print('Місто не знайдено. Спробуйте ще раз')
        break

    elif choice == "2":
        with open('history.txt', 'r', encoding="utf-8") as file:
            file1 = file.read()
            print(file1)
        break
    else:
        print("Спробуйте ще раз")