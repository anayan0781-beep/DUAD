import csv
from pathlib import Path


def load_video_games(csv_path):
    with csv_path.open("r", encoding="utf-8", newline="") as csv_file:
        reader = csv.reader(csv_file)
        next(reader, None)  # Salta la fila de encabezados.
        return list(reader)


def filter_games_by_developer(video_games, requested_developer):
    matching_games = []
    developer_to_find = requested_developer.casefold()

    for game in video_games:
        developer = game[2]  # El desarrollador está en la tercera columna.
        if developer.strip().casefold() == developer_to_find:
            matching_games.append(game)

    return matching_games


def show_games_by_developer(matching_games, requested_developer):
    if not matching_games:
        print(f"No hay videojuegos desarrollados por {requested_developer}.")
        return

    developer_name = matching_games[0][2].strip()
    print(f"\nVideojuegos desarrollados por {developer_name}:")

    for name, genre, developer, rating in matching_games:
        print(f"- {name} (Clasificación: {rating}, Género: {genre})")


def main():
    python_basics = Path(__file__).resolve().parent.parent
    csv_path = python_basics / "CSV_Handling" / "video_games.csv"

    requested_developer = input("Ingresá el nombre del desarrollador: ").strip()
    video_games = load_video_games(csv_path)
    matching_games = filter_games_by_developer(video_games, requested_developer)
    show_games_by_developer(matching_games, requested_developer)


if __name__ == "__main__":
    main()