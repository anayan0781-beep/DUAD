import csv
from pathlib import Path


def count_games_by_genre(csv_path):
    genre_counts = {}

    with csv_path.open("r", encoding="utf-8", newline="") as csv_file:
        reader = csv.reader(csv_file)
        next(reader, None)  # Salta la fila de encabezados.

        for _, genre, _, _ in reader:
            genre = genre.strip()
            genre_counts[genre] = genre_counts.get(genre, 0) + 1

    return genre_counts


def main():
    python_basics = Path(__file__).resolve().parent.parent
    csv_path = python_basics / "CSV_Handling" / "video_games.csv"
    genre_counts = count_games_by_genre(csv_path)

    print("Géneros encontrados:")
    for genre in sorted(genre_counts, key=str.casefold):
        print(f"{genre}: {genre_counts[genre]}")


if __name__ == "__main__":
    main()
    