
from data_loader import load_csv_data
from marine_analysis import (
    calculate_average,
    calculate_percentage_change,
    compare_species,
    determine_trend,
    find_unusual_changes,
    get_assessment_years,
    get_measurement_data,
)


def main():
    menhaden_data = load_csv_data(
        "marine_research_analyzer/data/AtlanticMenhaden.csv"
    )
    herring_data = load_csv_data(
        "marine_research_analyzer/data/AtlanticHerring.csv"
    )
    flounder_data = load_csv_data(
        "marine_research_analyzer/data/SummerFlounder.csv"
    )

    species_data = [
        ("Atlantic Menhaden", "Atlantic menhaden", menhaden_data),
        ("Atlantic Herring", "Atlantic herring", herring_data),
        ("Summer Flounder", "Summer flounder", flounder_data),
    ]

    measurement = "Catch"
    available_years = []

    for name, species, data in species_data:
        years = get_assessment_years(data)

        for year in years:
            if year not in available_years:
                available_years.append(year)

    print("Available assessment years:", available_years)

    selected_year = input(
        "Which assessment year would you like to analyze? "
    ).strip()

    while selected_year not in available_years:
        print("That year is not available. Please try again.")
        selected_year = input(
            "Which assessment year would you like to analyze? "
        ).strip()

    print("\nAnalyzing assessment year:", selected_year)

    species_results = []

    for name, species, data in species_data:
        print("\n" + name)

        values = get_measurement_data(
            data, selected_year, measurement, species
        )

        if not values:
            print("No data available for this assessment year.")
            continue

        average = calculate_average(values)
        trend = determine_trend(values)
        percentage_change = calculate_percentage_change(
            values[0], values[-1]
        )
        unusual_changes = find_unusual_changes(values)

        print("Measurement:", measurement)
        print("Number of observations:", len(values))
        print("Average Catch:", round(average, 2))
        print("Trend:", trend)
        print("Percentage change:", round(percentage_change, 2), "%")
        print("Unusual changes detected:", unusual_changes)

        species_results.append((name, values))

    if len(species_results) >= 2:
        print("\nSpecies Comparison")

        first_name, first_values = species_results[0]
        second_name, second_values = species_results[1]

        comparison = compare_species(
            first_name,
            first_values,
            second_name,
            second_values,
        )

        print(comparison)


if __name__ == "__main__":
    main()
