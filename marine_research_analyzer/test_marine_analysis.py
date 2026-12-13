
from marine_analysis import (
    calculate_average,
    calculate_percentage_change,
    compare_assessments,
    compare_species,
    determine_trend,
    find_unusual_changes,
    get_assessment_years,
    get_measurement_data,
)


def test_get_assessment_years():
    """Test getting the available NOAA assessment years."""
    data = [
        [],
        [],
        [],
        ["", "", "2018", "2019", "2020"],
    ]

    assert get_assessment_years(data) == [
        "2018", "2019", "2020"
    ]


def test_get_measurement_data():
    """Test retrieving measurement values for an assessment."""
    data = [[] for _ in range(8)]

    data[3] = ["", "", "2022", "2022", "2021"]
    data[5] = ["", "", "Catch", "Recruitment", "Catch"]

    data.extend([
        ["", "", "10", "20", "30"],
        ["", "", "15", "25", "35"],
        ["", "", "20", "30", "40"],
    ])

    assert get_measurement_data(
        data, "2022", "Catch"
    ) == [10.0, 15.0, 20.0]


def test_calculate_average():
    """Test calculating the average of measurement values."""
    assert calculate_average([10, 20, 30]) == 20
    assert calculate_average([5, 15]) == 10


def test_calculate_percentage_change():
    """Test calculating the percentage change between measurements."""
    assert calculate_percentage_change(100, 150) == 50
    assert calculate_percentage_change(200, 100) == -50
    assert calculate_percentage_change(50, 50) == 0


def test_determine_trend():
    """Test determining whether measurements rose, fell, or stayed the same."""
    assert determine_trend([10, 20, 30]) == "increasing"
    assert determine_trend([30, 20, 10]) == "decreasing"
    assert determine_trend([10, 10, 10]) == "stable"


def test_compare_assessments():
    """Test comparing measurements from two NOAA assessments."""
    first_values = [10, 20, 30]
    second_values = [15, 25, 35]

    assert compare_assessments(
        first_values, second_values
    ) == [5, 5, 5]


def test_compare_species():
    """Test comparing percentage changes between fish species."""
    assert compare_species(
        "Menhaden", [100, 90, 80],
        "Herring", [100, 70, 50]
    ) == "Herring had a greater percentage change than Menhaden"

    assert compare_species(
        "Menhaden", [100, 50],
        "Herring", [100, 80]
    ) == "Menhaden had a greater percentage change than Herring"

    assert compare_species(
        "Menhaden", [100, 50],
        "Herring", [200, 100]
    ) == "Both species had the same percentage change"

def test_find_unusual_changes():
    """Test identifying unusually large changes."""
    values = [10, 11, 12, 50, 51]

    assert find_unusual_changes(values) == [38]
    assert find_unusual_changes([10, 11, 12]) == []
    assert find_unusual_changes([]) == []
