import json
from pathlib import Path


def load_pokemon(json_path):
    with json_path.open("r", encoding="utf-8") as json_file:
        return json.load(json_file)


def show_pokemon_stats(pokemon_list):
    for pokemon in pokemon_list:
        stats = pokemon["stats"]

        print(f"Nombre: {pokemon['name']}")
        print(f"PS: {stats['hp']}")
        print(f"Ataque: {stats['attack']}")
        print(f"Defensa: {stats['defense']}")
        print(f"Velocidad: {stats['speed']}")
        print()


def main():
    python_basics = Path(__file__).resolve().parent.parent
    json_path = python_basics / "JSON_Handling" / "pokemon.json"

    pokemon_list = load_pokemon(json_path)
    show_pokemon_stats(pokemon_list)


if __name__ == "__main__":
    main()