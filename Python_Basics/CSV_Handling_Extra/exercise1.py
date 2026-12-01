import csv
from pathlib import Path


def show_video_games(csv_path):
    with csv_path.open("r", encoding="utf-8", newline="") as csv_file:
        reader = csv.reader(csv_file)
        next(reader, None)  # Salta la fila de encabezados.

        for name, genre, developer, rating in reader:
            print(f"Nombre: {name}")
            print(f"Género: {genre}")
            print(f"Desarrollador: {developer}")
            print(f"Clasificación: {rating}")
            print()


def main():
    python_basics = Path(__file__).resolve().parent.parent
    csv_path = python_basics / "CSV_Handling" / "video_games.csv"
    show_video_games(csv_path)


if __name__ == "__main__":
    main()
