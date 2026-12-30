import requests
from say import say


def get_fact():
    """
    функция получает факт по API
    """      
    response = requests.get("https://uselessfacts.jsph.pl/random.json")
    if response.status_code == 200:
        data = response.json()
        print(data["text"])
    else:
        return "произшла ошибка"


def get_fact_today():
    """
    функция получает факт дня по API
    """
    response = requests.get("https://uselessfacts.jsph.pl/today.json")
    if response.status_code == 200:
        data = response.json()
        print(data["text"])
    else:
        return "произшла ошибка"


text = get_fact_today()
say(125, 1.0, 1, text)
