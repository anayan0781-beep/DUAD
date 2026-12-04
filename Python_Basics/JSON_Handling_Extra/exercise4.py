import json
from pathlib import Path


def load_pokemon(json_path):
    with json_path.open("r", encoding="utf-8") as json_file:
        return json.load(json_file)


def calculate_average_level_by_type(pokemon_list):
    levels_by_type = {}

    for pokemon in pokemon_list:
        pokemon_type = pokemon["type"]
        level = pokemon["level"]

        if pokemon_type not in levels_by_type:
            levels_by_type[pokemon_type] = []

        levels_by_type[pokemon_type].append(level)

    averages_by_type = {}

    for pokemon_type, levels in levels_by_type.items():
        averages_by_type[pokemon_type] = sum(levels) / len(levels)

    return averages_by_type


def show_average_level_by_type(averages_by_type):
    for pokemon_type, average_level in sorted(averages_by_type.items()):
        print(f"Tipo: {pokemon_type} → Promedio de nivel: {average_level:.1f}")


def main():
    python_basics = Path(__file__).resolve().parent.parent
    json_path = python_basics / "JSON_Handling" / "pokemon.json"

    pokemon_list = load_pokemon(json_path)
    averages_by_type = calculate_average_level_by_type(pokemon_list)
    show_average_level_by_type(averages_by_type)


if __name__ == "__main__":
    main()