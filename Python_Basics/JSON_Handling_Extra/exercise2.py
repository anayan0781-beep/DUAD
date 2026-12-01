import json
from pathlib import Path


def show_pokemon_by_type(json_path, requested_type):
    with json_path.open("r", encoding="utf-8") as json_file:
        pokemon_list = json.load(json_file)

    found_match = False

    for pokemon in pokemon_list:
        pokemon_type = pokemon["type"].strip().casefold()

        if pokemon_type == requested_type.casefold():
            print(pokemon["name"])
            found_match = True

    if not found_match:
        print(f"No se encontraron Pokémon de tipo {requested_type}.")


def main():
    python_basics = Path(__file__).resolve().parent.parent
    json_path = python_basics / "JSON_Handling" / "pokemon.json"

    requested_type = input("Ingresá el tipo de Pokémon que querés buscar: ").strip()
    show_pokemon_by_type(json_path, requested_type)


if __name__ == "__main__":
    main()
    