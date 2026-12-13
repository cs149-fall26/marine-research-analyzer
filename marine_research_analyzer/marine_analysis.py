
"""Functions for analyzing the data inside of the NOAA marine fisheries"""


def get_assessment_years(data: list[list[str]]) -> list[str]:
    """Return the available NOAA assessment years."""
    years = []

    for year in data[3][2:]:
        if year and year not in years:
            years.append(year)

    return years



def get_measurement_data(
        data: list[list[str]], assessment_year: str,
        measurement: str, species: str = ""
) -> list[float]:
    """Return measurement values for a selected assessment and species."""
    measurement_columns = []

    for column in range(len(data[5])):
        correct_year = data[3][column] == assessment_year
        correct_measurement = data[5][column] == measurement

        correct_species = True
        if species:
            correct_species = (
                data[0][column].lower().startswith(species.lower())
            )

        if correct_year and correct_measurement and correct_species:
            measurement_columns.append(column)

    values = []

    for column in measurement_columns:
        for row in data[8:]:
            if row[column] != "":
                values.append(float(row[column]))

    return values



def calculate_average(values: list[float]) -> float:
    """Calculate and return the average of a measurement list."""
    total = 0

    for value in values:
        total += value

    average = total / len(values)

    return average


def calculate_percentage_change(
        old_value: float, new_value: float
) -> float:
    """Calculate the percentage change between two measurements."""
    change = new_value - old_value
    percentage = (change / old_value) * 100

    return percentage


def determine_trend(values: list[float]) -> str:
    """Determine whether measurements have risen, fallen, or stayed the same."""
    if values[-1] > values[0]:
        return "increasing"
    elif values[-1] < values[0]:
        return "decreasing"
    else:
        return "stable"


def compare_assessments(
        first_values: list[float], second_values: list[float]
) -> list[float]:
    """Compare measurements from two different NOAA assessments."""
    differences = []

    for index in range(len(first_values)):
        difference = second_values[index] - first_values[index]
        differences.append(difference)

    return differences


def compare_species(
        first_species: str, first_values: list[float],
        second_species: str, second_values: list[float]
) -> str:
    """Compare percentage changes in measurements between two species."""
    first_change = abs(calculate_percentage_change(
        first_values[0], first_values[-1]
    ))
    second_change = abs(calculate_percentage_change(
        second_values[0], second_values[-1]
    ))

    if first_change > second_change:
        return (
            f"{first_species} had a greater percentage change "
            f"than {second_species}"
        )
    elif second_change > first_change:
        return (
            f"{second_species} had a greater percentage change "
            f"than {first_species}"
        )
    else:
        return "Both species had the same percentage change"


def find_unusual_changes(values: list[float]) -> list[float]:
    """Identify unusually large changes in historical measurements."""
    changes = []

    for index in range(1, len(values)):
        change = values[index] - values[index - 1]
        changes.append(change)

    if not changes:
        return []

    total_change = 0

    for change in changes:
        total_change += abs(change)

    average_change = total_change / len(changes)
    unusual_changes = []

    for change in changes:
        if abs(change) > average_change * 2:
            unusual_changes.append(change)

    return unusual_changes
