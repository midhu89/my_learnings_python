import requests

base_url = "https://pokeapi.co/api/v2/"

# response = requests.get(base_url)

def get_pokemon_info(name):
    pokemon_url = f"{base_url}/pokemon/{pokemon_name}"
    print(pokemon_url)
    response = requests.get(pokemon_url)
    if response.status_code == 200:
        pokemon_data = response.json()
        return pokemon_data
    else:
        print("failed to retieve data")



pokemon_name = "pikachu"

pokemon_info_dict = get_pokemon_info(pokemon_name)
if pokemon_info_dict:
    print(f"{pokemon_info_dict['name']}")

