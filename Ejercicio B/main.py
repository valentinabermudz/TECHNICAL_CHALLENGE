import csv
from cleaner import clean_episode
from deduplicator import deduplicate
from report import generate_report

INPUT_FILE = "episodes.csv"
OUTPUT_FILE = "episodes_clean.csv"

def read_csv(file_path):
    episodes = []

    try:
        with open(file_path, newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) != 5:
                    print("Fila con número incorrecto de columnas:", row)
                    continue

                episode = {
                    "SeriesName": row[0],
                    "SeasonNumber": row[1],
                    "EpisodeNumber": row[2],
                    "EpisodeTitle": row[3],
                    "AirDate": row[4],
                }
                episodes.append(episode)
    except FileNotFoundError:
        print(f"Archivo no encontrado: {file_path}")

    return episodes


def write_csv(episodes, file_path):
    """Escribe una lista de episodios en un archivo CSV."""
    with open(file_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f,
                                fieldnames=["SeriesName", 
                                            "SeasonNumber", 
                                            "EpisodeNumber", 
                                            "EpisodeTitle", 
                                            "AirDate"])
        writer.writeheader()
        writer.writerows(episodes)


def main():
    """Función principal que ejecuta el proceso de limpieza, deduplicación y generación de reportes."""
    episodes = read_csv(INPUT_FILE)
    total_input = len(episodes)

    cleaned_episodes = []
    discarded = 0
    corrected = 0

    for episode in episodes:
        cleaned = clean_episode(episode)

        if cleaned is None:
            discarded += 1
            continue
        
        # Contamos los episodios corregidos durante la limpieza
        if (str(episode["SeasonNumber"]) != str(cleaned["SeasonNumber"]) or
            str(episode["EpisodeNumber"]) != str(cleaned["EpisodeNumber"]) or not
            cleaned["EpisodeTitle"] == "Untitled Episode" or
            cleaned["AirDate"] == "Unknown"
        ):
            corrected += 1

        cleaned_episodes.append(cleaned)
    
    final_episodes, stats = deduplicate(cleaned_episodes)
    
    duplicates = stats["duplicates"]
    total_output = stats["finals"]

    write_csv(final_episodes, OUTPUT_FILE)
    generate_report(total_input, total_output, discarded, corrected, duplicates)


if __name__ == "__main__":
    main()