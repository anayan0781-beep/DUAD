import csv
from pathlib import Path


def show_games_by_developer(csv_path, requested_developer):
    found_match = False
    developer_to_find = requested_developer.casefold()

    with csv_path.open("r", encoding="utf-8", newline="") as csv_file:
        reader = csv.reader(csv_file)
        next(reader, None)  # Salta la fila de encabezados.

        for name, genre, developer, rating in reader:
            if developer.strip().casefold() == developer_to_find:
                if not found_match:
                    print(f"\nVideojuegos desarrollados por {developer.strip()}:")
                    found_match = True

                print(f"- {name} (Clasificación: {rating}, Género: {genre})")

    if not found_match:
        print(f"No hay videojuegos desarrollados por {requested_developer}.")


def main():
    python_basics = Path(__file__).resolve().parent.parent
    csv_path = python_basics / "CSV_Handling" / "video_games.csv"

    requested_developer = input("Ingresá el nombre del desarrollador: ").strip()
    show_games_by_developer(csv_path, requested_developer)


if __name__ == "__main__":
    main()
    