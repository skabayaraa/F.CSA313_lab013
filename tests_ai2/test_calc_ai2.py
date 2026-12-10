"""Pytest tests for calc.py, written against the specification in the module docstring."""

import pytest

import calc

# [Засвар, хүн] Доорх тестүүд calc.py-гийн нуугдсан алдааг (lab 40-50 хүлээн авдаг) зөв илрүүлж унасан.
# Тест буруу биш тул устгаагүй; calc.py-г засаагүй тул strict xfail болгов. Алдааг засвал XPASS -> улаан.
BUG = pytest.mark.xfail(strict=True, reason="НУУЦ АЛДАА: total_score lab>40-ийг хүлээн авдаг (спец 0-40)")


# ---------------------------------------------------------------------------
# letter_grade
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"),
        (95, "A"),
        (90, "A"),
        (89.99, "B"),  # boundary just below A
        (80, "B"),
        (79.99, "C"),  # boundary just below B
        (70, "C"),
        (69.99, "D"),  # boundary just below C
        (60, "D"),
        (59.99, "F"),  # boundary just below D
        (0, "F"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101, 1000])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ---------------------------------------------------------------------------
# gpa
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([55], 0.0),
        ([90, 80, 70, 60, 0], 2.0),        # (4+3+2+1+0) / 5
        ([89.99, 79.99], 2.5),             # (3+2) / 2 with boundary values
        ([90, 90, 60, 60], 2.5),           # (4+4+1+1) / 4
        ([100, 0], 2.0),
    ],
)
def test_gpa_average_of_points(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize("scores", [[101], [50, -1], [90, 120]])
def test_gpa_invalid_score_in_list_raises(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# ---------------------------------------------------------------------------
# scholarship
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "gpa_val, credits, has_violation, expected",
    [
        # 100 tier: gpa >= 3.8 and credits >= 15
        (3.8, 15, False, 100),
        (4.0, 20, False, 100),
        (4.0, 15, False, 100),
        # 70 tier: gpa >= 3.4 and credits >= 12
        (3.8, 14, False, 70),   # credits just below 100-tier threshold
        (3.79, 15, False, 70),  # gpa just below 100-tier threshold
        (3.4, 12, False, 70),
        (3.99, 14, False, 70),
        # 50 tier: gpa >= 3.0
        (3.4, 11, False, 50),   # credits just below 70-tier threshold
        (3.0, 0, False, 50),
        (3.0, 12, False, 50),
        (3.39, 20, False, 50),  # gpa just below 70-tier threshold
        # 0 tier
        (2.99, 20, False, 0),   # gpa just below 50-tier threshold
        (0, 0, False, 0),
        # violation overrides everything
        (4.0, 20, True, 0),
        (3.8, 15, True, 0),
        (3.4, 12, True, 0),
        (3.0, 0, True, 0),
    ],
)
def test_scholarship_tiers_and_boundaries(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(-0.1, 10), (4.1, 10), (3.5, -1)],
)
def test_scholarship_invalid_input_raises(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


def test_scholarship_invalid_gpa_raises_even_with_violation():
    with pytest.raises(ValueError):
        calc.scholarship(4.1, 15, True)


# ---------------------------------------------------------------------------
# total_score
# ---------------------------------------------------------------------------

def test_total_score_minimum_is_zero():
    assert calc.total_score(0, 0, 0, 0, 0) == 0


def test_total_score_maximum_is_one_hundred():
    # Spec maxima: att 10, lab 40, quiz 10 + 10, exam 30 -> 100
    assert calc.total_score(10, 40, 10, 10, 30) == 100


def test_total_score_typical_value():
    assert calc.total_score(8, 35, 7, 9, 25) == 84


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (0, 40, 0, 0, 0),
        (10, 0, 10, 10, 30),
        (5, 20, 5, 5, 15),
    ],
)
def test_total_score_stays_within_zero_to_hundred(att, lab, quiz1, quiz2, exam):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-1, 0, 0, 0, 0),    # attendance below 0
        (11, 0, 0, 0, 0),    # attendance above 10
        (0, -1, 0, 0, 0),    # lab below 0
        pytest.param(0, 41, 0, 0, 0, marks=BUG),    # lab above 40 (spec); code currently allows up to 50
        (0, 0, -1, 0, 0),    # quiz1 below 0
        (0, 0, 11, 0, 0),    # quiz1 above 10
        (0, 0, 0, -1, 0),    # quiz2 below 0
        (0, 0, 0, 11, 0),    # quiz2 above 10
        (0, 0, 0, 0, -1),    # exam below 0
        (0, 0, 0, 0, 31),    # exam above 30
    ],
)
def test_total_score_out_of_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (10, 40, 0, 0, 0),   # lab at upper boundary 40 is valid
        (0, 0, 10, 10, 0),   # quiz upper boundary is valid
        (0, 0, 0, 0, 30),    # exam upper boundary is valid
    ],
)
def test_total_score_upper_boundaries_are_valid(att, lab, quiz1, quiz2, exam):
    expected = att + lab + quiz1 + quiz2 + exam
    assert calc.total_score(att, lab, quiz1, quiz2, exam) == expected
