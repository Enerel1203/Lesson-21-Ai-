import requests

def get_random_technology_fact():
    url = "https://uselessfacts.jsph.pl/api/v2/facts/random"
    response = requests.get(url)
    if response.status_code == 200:
        fact_data = response.json()
        print(f'Did you know? {fact_data["text"]}')
    else:
        print('Failed to fetch the fact')

def get_today_fact():
    url = "https://uselessfacts.jsph.pl/api/v2/facts/today"
    response = requests.get(url)
    if response.status_code == 200:
        fact_data = response.json()
        print(f'Today\'s Fact: {fact_data["text"]}')
    else:
        print('Failed to fetch the fact')

while True:
    user_input1= input('Type "today" to get today\'s fact, or type "random" for a random fact: ')
    if user_input1.lower() == "today":
        get_today_fact()
    elif user_input1.lower() == "random":
        get_random_technology_fact()
    else:
        print('Invalid input. Please try again.')