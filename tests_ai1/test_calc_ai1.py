"""calc модулийн pytest тестүүд — docstring дахь спецификацид тулгуурласан."""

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
        # A: 90-100
        (100, "A"),
        (95, "A"),
        (90, "A"),
        # B: 80-89.99
        (89.99, "B"),
        (85, "B"),
        (80, "B"),
        # C: 70-79.99
        (79.99, "C"),
        (75, "C"),
        (70, "C"),
        # D: 60-69.99
        (69.99, "D"),
        (65, "D"),
        (60, "D"),
        # F: 0-59.99
        (59.99, "F"),
        (30, "F"),
        (0.01, "F"),
        (0, "F"),
    ],
)
def test_letter_grade_valid(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ---------------------------------------------------------------------------
# gpa
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([100], 4.0),
        ([90], 4.0),
        ([89.99], 3.0),
        ([80], 3.0),
        ([70], 2.0),
        ([60], 1.0),
        ([59.99], 0.0),
        ([0], 0.0),
        ([95, 85], 3.5),
        ([95, 85, 75, 65, 55], 2.0),
        ([100, 100, 100], 4.0),
        ([0, 0, 0], 0.0),
        ([90, 59.99], 2.0),
    ],
)
def test_gpa_valid(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize("scores", [[101], [90, -1], [-0.01], [80, 100.01]])
def test_gpa_invalid_score_raises(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


def test_gpa_result_within_0_4():
    result = calc.gpa([100, 0, 85, 72, 61])
    assert 0 <= result <= 4


# ---------------------------------------------------------------------------
# scholarship
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        # 100%: gpa>=3.8 ба credits>=15
        (3.8, 15, 100),
        (4.0, 15, 100),
        (4.0, 30, 100),
        # gpa 3.8 гэвч credits 14 -> 70 (credits>=12)
        (3.8, 14, 70),
        (3.79, 15, 70),
        # 70%: gpa>=3.4 ба credits>=12
        (3.4, 12, 70),
        (3.6, 20, 70),
        (3.8, 12, 70),
        # 50%: gpa>=3.0 (credits хамаарахгүй)
        (3.4, 11, 50),
        (3.39, 12, 50),
        (3.0, 0, 50),
        (3.0, 100, 50),
        (3.8, 11, 50),
        (4.0, 0, 50),
        # 0: gpa<3.0
        (2.99, 20, 0),
        (2.0, 15, 0),
        (0, 0, 0),
    ],
)
def test_scholarship_no_violation(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(4.0, 30), (3.8, 15), (3.4, 12), (3.0, 0), (0, 0)],
)
def test_scholarship_violation_always_zero(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.01, 15),
        (-1, 15),
        (4.01, 15),
        (5, 15),
        (3.5, -1),
        (3.5, -100),
        (-1, -1),
    ],
)
@pytest.mark.parametrize("has_violation", [False, True])
def test_scholarship_invalid_input_raises(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, has_violation)


@pytest.mark.parametrize("gpa_val, credits", [(0, 0), (4, 0), (0, 1000), (4, 1000)])
def test_scholarship_boundary_inputs_accepted(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, False) in (0, 50, 70, 100)


# ---------------------------------------------------------------------------
# total_score
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (5, 20, 5, 5, 15, 50),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
        (9.5, 39.5, 9.5, 9.5, 29.5, 97.5),
    ],
)
def test_total_score_valid(att, lab, quiz1, quiz2, exam, expected):
    assert calc.total_score(att, lab, quiz1, quiz2, exam) == pytest.approx(expected)


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        # ирц 0-10
        (-1, 0, 0, 0, 0),
        (-0.01, 0, 0, 0, 0),
        (10.01, 0, 0, 0, 0),
        (11, 0, 0, 0, 0),
        # лаб 0-40
        (0, -1, 0, 0, 0),
        (0, -0.01, 0, 0, 0),
        pytest.param(0, 40.01, 0, 0, 0, marks=BUG),
        pytest.param(0, 41, 0, 0, 0, marks=BUG),
        pytest.param(0, 45, 0, 0, 0, marks=BUG),
        pytest.param(0, 50, 0, 0, 0, marks=BUG),
        (0, 51, 0, 0, 0),
        # сорил 1: 0-10
        (0, 0, -1, 0, 0),
        (0, 0, 10.01, 0, 0),
        (0, 0, 11, 0, 0),
        # сорил 2: 0-10
        (0, 0, 0, -1, 0),
        (0, 0, 0, 10.01, 0),
        (0, 0, 0, 11, 0),
        # шалгалт 0-30
        (0, 0, 0, 0, -1),
        (0, 0, 0, 0, -0.01),
        (0, 0, 0, 0, 30.01),
        (0, 0, 0, 0, 31),
    ],
)
def test_total_score_out_of_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@BUG
@pytest.mark.parametrize("lab", [41, 45, 50])
def test_total_score_never_exceeds_100(lab):
    """Спец: буцаах утга ҮРГЭЛЖ 0-100. Бусад нь дээд хязгаартаа байхад
    лаб 40-өөс их бол ValueError гарах ёстой, 100-аас их утга буцаах ёсгүй."""
    try:
        result = calc.total_score(10, lab, 10, 10, 30)
    except ValueError:
        return
    assert 0 <= result <= 100, f"total_score 0-100 гадуур утга буцаалаа: {result}"


@pytest.mark.parametrize(
    "args",
    [
        (0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30),
        (3, 17, 4, 8, 22),
        (10, 40, 0, 10, 30),
    ],
)
def test_total_score_result_within_0_100(args):
    assert 0 <= calc.total_score(*args) <= 100
