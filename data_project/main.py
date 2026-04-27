from data_organizer.core import DataOrganizer
from data_organizer.io_operations import save_csv, save_json, load_csv
from data_organizer.processing import clean_data, analyze
from data_organizer.visualization import plot_scores

def main():
    organizer = DataOrganizer()

    # Adding records
    organizer.add_record("Alice", 20, "alice@mail.com", 85)
    organizer.add_record("Bob", 22, "bob@mail.com", 90)
    organizer.add_record("Charlie", 21, "charlie@mail.com", 78)

    # Save files
    save_csv(organizer.data, "data.csv")
    save_json(organizer.data, "data.json")

    # Load and process
    df = load_csv("data.csv")
    df_clean = clean_data(df)

    # Analysis
    stats = analyze(df_clean)
    print("Analysis:", stats)

    # Visualization
    plot_scores(df_clean)

if __name__ == "__main__":
    main()