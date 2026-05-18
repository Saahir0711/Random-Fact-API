import requests

#I don't think the urls given work only the general_url does.

tech_url = "https://uselessfacts.jsph.pl/category/Technology.json?language=en"
general_url = "https://uselessfacts.jsph.pl/random.json?language=en"
science_url = "https://uselessfacts.jsph.pl/category/Science.json?language=en"
history_url = "https://uselessfacts.jsph.pl/category/History.json?language=en"

def get_random_technology_fact():
    response = requests.get(tech_url)
    if response.status_code == 200:
        fact_data = response.json()
        print(f"Did you know? {fact_data['text']}")
    else:
        print("Failed to fetch fact")
def get_random_general_fact():
    response = requests.get(general_url)
    if response.status_code == 200:
        fact_data = response.json()
        print(f"Did you know? {fact_data['text']}")
    else:
        print("Failed to fetch fact")

def get_random_science_fact():
    response = requests.get(science_url)
    if response.status_code == 200:
        fact_data = response.json()
        print(f"Did you know? {fact_data['text']}")
    else:
        print("Failed to fetch fact")

def get_random_history_fact():
    response = requests.get(history_url)
    if response.status_code == 200:
        fact_data = response.json()
        print(f"Did you know? {fact_data['text']}")
    else:
        print("Failed to fetch fact")


while True:
    user_input = input("Press t to get a random technology fact, g to get a random general fact, s to get a random science fact, h to get a random history fact or type 'q' to quit...")
    if user_input.lower() == "q":
        break
    elif user_input.lower() == "t":
        get_random_technology_fact()
    elif user_input.lower() == "g":
        get_random_general_fact()
    elif user_input.lower() == "s":
        get_random_science_fact()
    elif user_input.lower() == "h":
        get_random_history_fact()
    else:
        print("Invalid input, please try again/")