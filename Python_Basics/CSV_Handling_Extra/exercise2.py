import csv
from pathlib import Path


def load_video_games(csv_path):
    with csv_path.open("r", encoding="utf-8", newline="") as csv_file:
        reader = csv.reader(csv_file)
        next(reader, None)  # Salta los encabezados.
        return list(reader)


def filter_games_by_rating(video_games, requested_rating):
    matching_games = []

    for game in video_games:
        rating = game[3]  # La clasificación está en la cuarta columna.
        if rating.strip().upper() == requested_rating:
            matching_games.append(game)

    return matching_games


def show_games_by_rating(matching_games, requested_rating):
    if not matching_games:
        print(f"No hay videojuegos con la clasificación {requested_rating}.")
        return

    for name, genre, developer, rating in matching_games:
        print(f"\nNombre: {name}")
        print(f"Género: {genre}")
        print(f"Desarrollador: {developer}")
        print(f"Clasificación: {rating}")


def main():
    python_basics = Path(__file__).resolve().parent.parent
    csv_path = python_basics / "CSV_Handling" / "video_games.csv"

    requested_rating = input("Ingresá una clasificación ESRB: ").strip().upper()
    video_games = load_video_games(csv_path)
    matching_games = filter_games_by_rating(video_games, requested_rating)
    show_games_by_rating(matching_games, requested_rating)


if __name__ == "__main__":
    main()