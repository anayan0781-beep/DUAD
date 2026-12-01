import csv
from pathlib import Path


def show_games_by_rating(csv_path, requested_rating):
    found_match = False

    with csv_path.open("r", encoding="utf-8", newline="") as csv_file:
        reader = csv.reader(csv_file)
        next(reader, None)  # Salta los encabezados.

        for name, genre, developer, rating in reader:
            if rating.strip().upper() == requested_rating:
                print(f"\nNombre: {name}")
                print(f"Género: {genre}")
                print(f"Desarrollador: {developer}")
                print(f"Clasificación: {rating}")
                found_match = True

    if not found_match:
        print(f"No hay videojuegos con la clasificación {requested_rating}.")


def main():
    python_basics = Path(__file__).resolve().parent.parent
    csv_path = python_basics / "CSV_Handling" / "video_games.csv"

    requested_rating = input("Ingresá una clasificación ESRB: ").strip().upper()
    show_games_by_rating(csv_path, requested_rating)


if __name__ == "__main__":
    main()
    