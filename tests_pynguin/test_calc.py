#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_8 = calc_.gpa(scores=b")V")
    assert var_8 == pytest.approx(1.5, abs=0.01, rel=0.01)


def test_1():
    var_8 = calc_.gpa(scores={True, 2})
    assert var_8 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_41 = calc_.scholarship(gpa_val=var_8, credits=var_8, has_violation=var_8)
    assert var_41 == 0
    var_53 = calc_.total_score(
        att=var_41, lab=False, quiz1=var_41, quiz2=var_41, exam=var_8
    )
    assert var_53 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-578)


def test_2():
    var_74 = calc_.scholarship(gpa_val=1, credits=False, has_violation=set())
    assert var_74 == 0


def test_3():
    var_8 = calc_.gpa(scores={True, 2})
    assert var_8 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_41 = calc_.scholarship(gpa_val=True, credits=var_8, has_violation=var_8)
    assert var_41 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_41)


def test_4():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"PTd\x86{\x98\x08kO\x00")


def test_5():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=1307.33, credits=calc_.letter_grade, has_violation=abs
        )


def test_6():
    var_8 = calc_.gpa(scores={False})
    assert var_8 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_79 = calc_.total_score(
        att=var_8, lab=var_8, quiz1=var_8, quiz2=var_8, exam=var_8
    )
    assert var_79 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_7():
    var_0 = lambda *args, **kwargs: [3303, -2578, -1231.92]
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=1339, quiz1=var_0, quiz2=var_0, exam=var_0)


def test_8():
    var_0 = lambda *args, **kwargs: [3303, -2578, -1231.92]
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-16.47,
            lab=complex,
            quiz1=complex(-606.30624, -3191.821),
            quiz2=var_0,
            exam=bytes,
        )


def test_9():
    var_8 = calc_.gpa(scores={True, 2})
    assert var_8 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_41 = calc_.scholarship(gpa_val=var_8, credits=var_8, has_violation=int)
    assert var_41 == 0


def test_10():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-1640.3, credits=-664, has_violation=())


def test_11():
    var_38 = calc_.gpa(scores=(True,))
    assert var_38 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_38, lab=var_38, quiz1=-854, quiz2=var_38, exam=var_38)


def test_12():
    var_8 = calc_.gpa(scores=b"\x02N")
    assert var_8 == pytest.approx(1.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"9B\x8b\xc6\x08\xf5lr\xbb('\xf2\xa3\x80\xab\xce\x95")


def test_13():
    var_8 = calc_.gpa(scores={True, 2})
    assert var_8 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_8,
            lab=-4709.52,
            quiz1=complex(-1227.58105, 1613.851637),
            quiz2=(),
            exam=-2094.18,
        )


def test_14():
    var_8 = calc_.gpa(scores={True, 2})
    assert var_8 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_41 = calc_.scholarship(gpa_val=var_8, credits=var_8, has_violation=int)
    assert var_41 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=100,
            lab=var_41,
            quiz1=var_41,
            quiz2=complex(1040.7318442, 2181.690757),
            exam=var_8,
        )


def test_15():
    var_8 = calc_.gpa(scores={False})
    assert var_8 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_41 = calc_.scholarship(gpa_val=3.8, credits=var_8, has_violation=var_8)
    assert var_41 == 50
    with pytest.raises(ValueError):
        calc_.total_score(att=var_8, lab=var_8, quiz1=390.31, quiz2=var_41, exam=list)


def test_16():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=True, credits=-265.55, has_violation={})


def test_17():
    var_8 = calc_.gpa(scores={True, 2})
    assert var_8 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_41 = calc_.scholarship(gpa_val=var_8, credits=var_8, has_violation=var_8)
    assert var_41 == 0
    var_53 = calc_.total_score(
        att=var_41, lab=False, quiz1=var_41, quiz2=var_41, exam=var_8
    )
    assert var_53 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_55 = calc_.scholarship(gpa_val=True, credits=var_41, has_violation=var_8)
    assert var_55 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_55, lab=var_8, quiz1=var_53, quiz2=-431, exam="A-A-C-A"
        )


def test_18():
    var_8 = calc_.gpa(scores={True, 2})
    assert var_8 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_41 = calc_.scholarship(gpa_val=var_8, credits=var_8, has_violation=var_8)
    assert var_41 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_41, lab=var_8, quiz1=var_41, quiz2=var_41, exam=-2019.53
        )


def test_19():
    var_8 = calc_.gpa(scores={True, 2})
    assert var_8 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_41 = calc_.scholarship(gpa_val=var_8, credits=var_8, has_violation=var_8)
    assert var_41 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_8, lab=False, quiz1=var_41, quiz2=15, exam=abs)


def test_20():
    var_8 = calc_.gpa(scores={False})
    assert var_8 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_41 = calc_.scholarship(gpa_val=3.8, credits=var_8, has_violation=var_8)
    assert var_41 == 50


def test_21():
    var_8 = 985.19
    var_41 = calc_.scholarship(gpa_val=2, credits=var_8, has_violation=var_8)
    assert var_41 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_41, lab=False, quiz1=var_41, quiz2=var_41, exam=var_8)
