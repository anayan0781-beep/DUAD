import json
from pathlib import Path


def show_average_level_by_type(json_path):
    with json_path.open("r", encoding="utf-8") as json_file:
        pokemon_list = json.load(json_file)

    levels_by_type = {}

    for pokemon in pokemon_list:
        pokemon_type = pokemon["type"]
        level = pokemon["level"]

        if pokemon_type not in levels_by_type:
            levels_by_type[pokemon_type] = []

        levels_by_type[pokemon_type].append(level)

    for pokemon_type, levels in sorted(levels_by_type.items()):
        average_level = sum(levels) / len(levels)
        print(f"Tipo: {pokemon_type} → Promedio de nivel: {average_level:.1f}")


def main():
    python_basics = Path(__file__).resolve().parent.parent
    json_path = python_basics / "JSON_Handling" / "pokemon.json"
    show_average_level_by_type(json_path)


if __name__ == "__main__":
    main()
    