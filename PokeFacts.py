import requests
import random
import time

WEBHOOK_URL = "https://discord.com/api/webhooks/1490446051277275208/3ApOuL1zy4-lnsnDjgP__FWmBBq_NrLsGPz6PJzsJVs0-TihPrWBs6h7SYAbSCHckUAg"


def send_discord_notification(name, types, height, weight, image, description):
    embed = {
        "title": f"🎴 Pokémon of the Day: {name.capitalize()}",
        "description": description,
        "color": 0xFF0000,
        "fields": [
            {"name": "Type", "value": types, "inline": True},
            {"name": "Height", "value": f"{height} m", "inline": True},
            {"name": "Weight", "value": f"{weight} kg", "inline": True},
        ],
        "thumbnail": {"url": image}
    }
    data = {"embeds": [embed]}
    discord_response = requests.post(WEBHOOK_URL, json=data)
    print(f"Discord response: {discord_response.status_code}")

while True:
    number = random.randint(1, 1025)
    response = requests.get(f"https://pokeapi.co/api/v2/pokemon/{number}")
    data = response.json()

    name = data["name"]
    height = data["height"] / 10
    weight = data["weight"] / 10
    types = data["types"][0]["type"]["name"].capitalize()
    image = data["sprites"]["front_default"]


    species_response = requests.get(f"https://pokeapi.co/api/v2/pokemon-species/{number}")
    species_data = species_response.json()
    entries = species_data["flavor_text_entries"]
    english_entries = list(dict.fromkeys([e["flavor_text"].replace("\n", " ").replace("\f", " ") for e in entries if e["language"]["name"] == "en"]))
    description = " ".join(english_entries[:3])
    description = description.replace("POKéMON", "Pokémon")
    
    print(f"Name: {name}")
    print(f"Type: {types}")
    print(f"Height: {height}")
    print(f"Weight: {weight}")
    print(f"Image: {image}")
    print(f"Description: {description}")    

    message = f"🎴 Pokemon of the day!\nName: {name}\nType: {types}\nHeight: {height}\nWeight: {weight}"



    send_discord_notification(name, types, height, weight, image, description)
    print("Sent to Discord!")
    time.sleep(1)