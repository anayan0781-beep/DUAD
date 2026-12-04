import json
from pathlib import Path


def load_pokemon(json_path):
    with json_path.open("r", encoding="utf-8") as json_file:
        return json.load(json_file)


def show_pokemon(pokemon_list):
    for pokemon in pokemon_list:
        print(f"Nombre: {pokemon['name']}")
        print(f"Tipo: {pokemon['type']}")
        print(f"Nivel: {pokemon['level']}")
        print()


def main():
    python_basics = Path(__file__).resolve().parent.parent
    json_path = python_basics / "JSON_Handling" / "pokemon.json"

    pokemon_list = load_pokemon(json_path)
    show_pokemon(pokemon_list)


if __name__ == "__main__":
    main()