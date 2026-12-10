"""Second-pass pytest tests for calc.py aimed at surviving mutants.

Most survivors change only the ValueError message text, so these tests
assert the exact message with an anchored regex match.
"""

import re

import pytest

import calc


def _exact(msg):
    """Regex that only matches the full message, so XX-wrapped or re-cased variants fail."""
    return "^" + re.escape(msg) + "$"


# ---------------------------------------------------------------------------
# letter_grade: exact error message (kills ValueError(None) mutant)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("score", [-1, -0.01, 101, 100.01])
def test_letter_grade_error_message_is_exact(score):
    expected = f"Оноо 0-100 хооронд байх ёстой: {score}"
    with pytest.raises(ValueError, match=_exact(expected)):
        calc.letter_grade(score)


# ---------------------------------------------------------------------------
# gpa: exact error message for empty input
# ---------------------------------------------------------------------------

def test_gpa_empty_error_message_is_exact():
    with pytest.raises(ValueError, match=_exact("Дүнгүй голч бодох боломжгүй")):
        calc.gpa([])


# ---------------------------------------------------------------------------
# scholarship: exact error message for invalid input
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "gpa_val, credits, has_violation",
    [
        (-0.1, 10, False),
        (4.1, 10, False),
        (3.5, -1, False),
        (4.1, 15, True),
    ],
)
def test_scholarship_error_message_is_exact(gpa_val, credits, has_violation):
    with pytest.raises(ValueError, match=_exact("Буруу оролт")):
        calc.scholarship(gpa_val, credits, has_violation)


# ---------------------------------------------------------------------------
# total_score: exact error messages per field
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "args, message",
    [
        ((-1, 0, 0, 0, 0), "Ирц 0-10 хооронд"),
        ((11, 0, 0, 0, 0), "Ирц 0-10 хооронд"),
        ((0, -1, 0, 0, 0), "Лаб 0-40 хооронд"),
        ((0, 0, -1, 0, 0), "Сорил 0-10 хооронд"),
        ((0, 0, 11, 0, 0), "Сорил 0-10 хооронд"),
        ((0, 0, 0, -1, 0), "Сорил 0-10 хооронд"),
        ((0, 0, 0, 11, 0), "Сорил 0-10 хооронд"),
        ((0, 0, 0, 0, -1), "Шалгалт 0-30 хооронд"),
        ((0, 0, 0, 0, 31), "Шалгалт 0-30 хооронд"),
    ],
)
def test_total_score_error_message_is_exact(args, message):
    with pytest.raises(ValueError, match=_exact(message)):
        calc.total_score(*args)


# ---------------------------------------------------------------------------
# total_score: lab upper bound
# Spec says lab is 0-40, so 51 must be rejected. This kills the mutant that
# changes the check to `lab > 51`, which lets 51 through.
# ---------------------------------------------------------------------------

def test_total_score_lab_51_is_rejected():
    with pytest.raises(ValueError):
        calc.total_score(0, 51, 0, 0, 0)
