#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_42 = calc_.gpa(scores=[21, 3.0])
    assert var_42 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_1():
    with pytest.raises(ValueError):
        calc_.gpa(scores=())


def test_2():
    var_42 = calc_.gpa(scores=[21, 3.0])
    assert var_42 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_46 = calc_.scholarship(gpa_val=True, credits=var_42, has_violation=var_42)
    assert var_46 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=(3, False, -1))


def test_3():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\xe6!\xa7\xfe\xdaBz\xc1")


def test_4():
    with pytest.raises(ValueError):
        calc_.gpa(
            scores=b"\x02B\x18/\xad\xed\x82\xa7\xf3\xdf\x11\xfe-\xd3\xfb\xca\xacu"
        )


def test_5():
    var_2 = calc_.letter_grade(score=80)
    assert var_2 == "B"


def test_6():
    var_42 = calc_.gpa(scores=[False])
    assert var_42 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_61 = calc_.total_score(
        att=var_42, lab=var_42, quiz1=var_42, quiz2=var_42, exam=var_42
    )
    assert var_61 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_7():
    var_89 = lambda *args, **kwargs: False
    with pytest.raises(ValueError):
        calc_.total_score(att=-1635.35, lab=(), quiz1=-2327, quiz2=var_89, exam=var_89)


def test_8():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=1856,
            lab=set(),
            quiz1={
                "Оноо 0-100 хооронд байх ёстой: ": True,
                "Дүнгүй голч бодох боломжгүй": -1539.37,
                "Лаб 0-40 хооронд": True,
            },
            quiz2=True,
            exam=set(),
        )


def test_9():
    var_64 = calc_.scholarship(gpa_val=False, credits=True, has_violation=None)
    assert var_64 == 0


def test_10():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"OK\x8a\xef\x08\xe9<|\x95\x96\xbdZ\xdb)\x0f")


def test_11():
    var_42 = calc_.gpa(scores=[21, 3.0])
    assert var_42 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_46 = calc_.scholarship(
        gpa_val=var_42, credits=var_42, has_violation=calc_.scholarship
    )
    assert var_46 == 0


def test_12():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"Z\x80MT\xe6\xfb@\x0es\xfab\xb8\x10\x83\xd9\xb6\x80\xb2")


def test_13():
    var_42 = 2494.65
    var_51 = list
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_42, credits=var_42, has_violation=var_51)


def test_14():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-1247,
            credits={
                "Ирц 0-10 хооронд": "PTkq0~[#\nChr=C)-7<",
                "Оноо 0-100 хооронд байх ёстой: ": -1399.39,
                "Оноо 0-100 хооронд байх ёстой: ": False,
            },
            has_violation=b"\x01\x04",
        )


def test_15():
    var_42 = calc_.gpa(scores=[21, 3.0])
    assert var_42 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_42, lab=4127.74, quiz1=var_42, quiz2=var_42, exam=var_42
        )


def test_16():
    var_42 = calc_.gpa(scores=[21, 3.0])
    assert var_42 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_42, credits=-1429, has_violation=int)


def test_17():
    var_42 = calc_.gpa(scores=[21, 3.0])
    assert var_42 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False, lab=var_42, quiz1=891.75, quiz2=var_42, exam=var_42
        )


def test_18():
    var_42 = calc_.gpa(scores=[21, 3.0])
    assert var_42 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_46 = calc_.scholarship(gpa_val=True, credits=var_42, has_violation=var_42)
    assert var_46 == 0
    var_53 = 1343.6827533187934
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=var_46, quiz1=var_42, quiz2=var_42, exam=var_53)


def test_19():
    var_42 = calc_.gpa(scores=[21, 3.0])
    assert var_42 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_46 = calc_.scholarship(gpa_val=True, credits=var_42, has_violation=var_42)
    assert var_46 == 0
    var_53 = -703.3
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=var_46, quiz1=var_42, quiz2=var_42, exam=var_53)


def test_20():
    var_42 = calc_.gpa(scores=[21, 3.0])
    assert var_42 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_46 = calc_.scholarship(gpa_val=3.4, credits=var_42, has_violation=var_42)
    assert var_46 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_42,
            lab=-2783.25,
            quiz1=lambda *args, **kwargs: "D-Буруу оролт-F",
            quiz2=var_42,
            exam=None,
        )


def test_21():
    var_42 = calc_.gpa(scores=[21, 3.0])
    assert var_42 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_46 = calc_.scholarship(gpa_val=True, credits=var_42, has_violation=var_42)
    assert var_46 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_42, lab=var_42, quiz1=var_46, quiz2=-1926.47, exam=())


def test_22():
    var_42 = calc_.gpa(scores=[21, 3.0])
    assert var_42 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_46 = calc_.scholarship(gpa_val=3.4, credits=var_42, has_violation=var_42)
    assert var_46 == 50


def test_23():
    var_42 = calc_.gpa(scores=[21, 3.0])
    assert var_42 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_46 = calc_.scholarship(gpa_val=True, credits=var_42, has_violation=var_42)
    assert var_46 == 0
    var_53 = 1324.1213738093008
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_42, lab=var_42, quiz1=var_46, quiz2=var_53, exam=863.35
        )


def test_24():
    var_42 = calc_.gpa(scores=[21, 3.0])
    assert var_42 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_72 = calc_.scholarship
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_42, lab=False, quiz1=-2538.59, quiz2={"B": 15}, exam=var_72
        )
