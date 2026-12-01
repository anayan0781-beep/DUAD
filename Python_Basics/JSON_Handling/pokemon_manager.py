import json


def load_pokemon():
    with open("pokemon.json", "r", encoding="utf-8") as file:
        pokemon_list = json.load(file)

    return pokemon_list


def create_pokemon():
    name = input("Ingrese el nombre del Pokémon: ")
    pokemon_type = input("Ingrese el tipo del Pokémon: ")
    level = int(input("Ingrese el nivel del Pokémon: "))
    weight = float(input("Ingrese el peso del Pokémon (kg): "))

    shiny_answer = input("¿El Pokémon es shiny? (si/no): ")
    is_shiny = shiny_answer.strip().lower() == "si"

    held_item = input("Ingrese el objeto equipado (opcional): ")

    if held_item == "":
        held_item = None

    skills = []

    for i in range(4):
        skill = input("Ingrese una habilidad: ")
        skills.append(skill)

    stats = {
        "hp": int(input("Ingrese los puntos de salud (HP): ")),
        "attack": int(input("Ingrese el ataque: ")),
        "defense": int(input("Ingrese la defensa: ")),
        "sp_attack": int(input("Ingrese el ataque especial: ")),
        "sp_defense": int(input("Ingrese la defensa especial: ")),
        "speed": int(input("Ingrese la velocidad: "))
    }

    new_pokemon = {
        "name": name,
        "type": pokemon_type,
        "level": level,
        "weight_kg": weight,
        "is_shiny": is_shiny,
        "held_item": held_item,
        "skills": skills,
        "stats": stats
    }

    print("Información del nuevo Pokémon:")
    print("Nombre:", name)
    print("Tipo:", pokemon_type)
    print("Nivel:", level)
    print("Peso:", weight)
    print("Es shiny:", is_shiny)
    print("Objeto equipado:", held_item)
    print("Habilidades:", skills)
    print("Estadísticas:", stats)

    return new_pokemon


def save_pokemon(pokemon_list):
    with open("pokemon.json", "w", encoding="utf-8") as file:
        json.dump(pokemon_list, file, indent=4, ensure_ascii=False)


def main():
    pokemon_list = load_pokemon()

    new_pokemon = create_pokemon()

    pokemon_list.append(new_pokemon)

    save_pokemon(pokemon_list)

    print("Total de Pokémon:", len(pokemon_list))
    print("¡Pokémon agregado correctamente!")


if __name__ == "__main__":
    main()
    