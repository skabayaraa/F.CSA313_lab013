"""calc модулийн 2-р давталтын тестүүд — mutmut-ын амьд үлдсэн мутантуудыг алах зорилготой.

Амьд үлдсэн 25 мутант бүгд ValueError-ын МЕССЕЖИЙГ өөрчилсөн байсан
(None, "XX...XX", жижиг үсэг, том үсэг). Өмнөх тестүүд зөвхөн
pytest.raises(ValueError)-оор төрлийг нь шалгадаг байсан тул эдгээрийг
илрүүлж чадаагүй. Энд мессежийг str(exc) == ... гэж ЯГ тэнцүүгээр шалгана.

АНХААР: Мессежийн текст docstring-ийн спецификацид тодорхойлогдоогүй тул
эдгээр тест нь хэрэгжүүлэлтийн нарийн ширийнийг бэхэлдэг (мессеж
өөрчлөгдвөл унана).

Лабын дээд хязгаарын алдаа (lab 40.01-50 үед ValueError гарахгүй) байгаа
тул энд лабын мессежийг зөвхөн оригинал код дээр ValueError гаргадаг
утгуудаар (lab < 0 эсвэл lab > 50) шалгана.
"""

import pytest

import calc


def _message(excinfo):
    return str(excinfo.value)


# ---------------------------------------------------------------------------
# letter_grade — mutant: x_letter_grade__mutmut_6 (ValueError(None))
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("score", [-1, -0.01, 100.01, 101])
def test_letter_grade_error_message_exact(score):
    with pytest.raises(ValueError) as excinfo:
        calc.letter_grade(score)
    assert _message(excinfo) == f"Оноо 0-100 хооронд байх ёстой: {score}"


# ---------------------------------------------------------------------------
# gpa — mutants: x_gpa__mutmut_2..5
# ---------------------------------------------------------------------------

def test_gpa_empty_error_message_exact():
    with pytest.raises(ValueError) as excinfo:
        calc.gpa([])
    assert _message(excinfo) == "Дүнгүй голч бодох боломжгүй"


def test_gpa_invalid_score_propagates_letter_grade_message():
    with pytest.raises(ValueError) as excinfo:
        calc.gpa([90, 101])
    assert _message(excinfo) == "Оноо 0-100 хооронд байх ёстой: 101"


# ---------------------------------------------------------------------------
# scholarship — mutants: x_scholarship__mutmut_9..12
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "gpa_val, credits, has_violation",
    [
        (-0.01, 15, False),
        (4.01, 15, False),
        (3.5, -1, False),
        (-0.01, 15, True),
        (4.01, 15, True),
        (3.5, -1, True),
    ],
)
def test_scholarship_error_message_exact(gpa_val, credits, has_violation):
    with pytest.raises(ValueError) as excinfo:
        calc.scholarship(gpa_val, credits, has_violation)
    assert _message(excinfo) == "Буруу оролт"


# ---------------------------------------------------------------------------
# total_score — mutants: x_total_score__mutmut_6..9, 15..18, 30..33, 39..42
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "args, expected_message",
    [
        # ирц (mutmut_6..9)
        ((-1, 0, 0, 0, 0), "Ирц 0-10 хооронд"),
        ((10.01, 0, 0, 0, 0), "Ирц 0-10 хооронд"),
        # лаб (mutmut_15..18) — 40.01-50 мужийг санаатайгаар оруулаагүй
        ((0, -1, 0, 0, 0), "Лаб 0-40 хооронд"),
        ((0, -0.01, 0, 0, 0), "Лаб 0-40 хооронд"),
        ((0, 51, 0, 0, 0), "Лаб 0-40 хооронд"),
        # сорил 1 ба 2 (mutmut_30..33)
        ((0, 0, -1, 0, 0), "Сорил 0-10 хооронд"),
        ((0, 0, 10.01, 0, 0), "Сорил 0-10 хооронд"),
        ((0, 0, 0, -1, 0), "Сорил 0-10 хооронд"),
        ((0, 0, 0, 10.01, 0), "Сорил 0-10 хооронд"),
        # шалгалт (mutmut_39..42)
        ((0, 0, 0, 0, -1), "Шалгалт 0-30 хооронд"),
        ((0, 0, 0, 0, 30.01), "Шалгалт 0-30 хооронд"),
    ],
)
def test_total_score_error_message_exact(args, expected_message):
    with pytest.raises(ValueError) as excinfo:
        calc.total_score(*args)
    assert _message(excinfo) == expected_message
