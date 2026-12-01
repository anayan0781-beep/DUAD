import json
from pathlib import Path


def show_pokemon_stats(json_path):
    with json_path.open("r", encoding="utf-8") as json_file:
        pokemon_list = json.load(json_file)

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
    show_pokemon_stats(json_path)


if __name__ == "__main__":
    main()
    