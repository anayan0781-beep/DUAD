import json
from pathlib import Path


def load_pokemon(json_path):
    with json_path.open("r", encoding="utf-8") as json_file:
        return json.load(json_file)


def filter_pokemon_by_type(pokemon_list, requested_type):
    matching_pokemon = []
    type_to_find = requested_type.casefold()

    for pokemon in pokemon_list:
        pokemon_type = pokemon["type"].strip().casefold()
        if pokemon_type == type_to_find:
            matching_pokemon.append(pokemon)

    return matching_pokemon


def show_pokemon_by_type(matching_pokemon, requested_type):
    if not matching_pokemon:
        print(f"No se encontraron Pokémon de tipo {requested_type}.")
        return

    for pokemon in matching_pokemon:
        print(pokemon["name"])


def main():
    python_basics = Path(__file__).resolve().parent.parent
    json_path = python_basics / "JSON_Handling" / "pokemon.json"

    requested_type = input("Ingresá el tipo de Pokémon que querés buscar: ").strip()
    pokemon_list = load_pokemon(json_path)
    matching_pokemon = filter_pokemon_by_type(pokemon_list, requested_type)
    show_pokemon_by_type(matching_pokemon, requested_type)


if __name__ == "__main__":
    main()