import requests
from say import say
def get_fakt():

    response = requests.get("https://uselessfacts.jsph.pl/random.json")
    if response.status_code == 200:
        data = response.json()
        print (data["text"])
    else:
        return "произшла ошибка"
text = get_fakt()
say(125, 1.0, 1, text)
