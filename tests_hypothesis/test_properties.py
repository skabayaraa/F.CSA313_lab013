"""Хэсэг B: calc.py-гийн шинж чанарт суурилсан тестүүд (Hypothesis).

Шинж чанар бүрийн төрлийг (Лекц 13-ын каталог) тайлбарт бичсэн:
  [гаралтын олонлог] [муж/инвариант] [алдааны гэрээ] [метаморф] [монотон] [oracle]

total_score-ийн алдааны гэрээг ТАЛБАР БҮРД тусад нь шалгана: нэг талбарыг спецификацийн
мужаас гадуур (доод БА дээд талд) үүсгэж, бусад дөрвийг мужид нь үүсгэнэ.
"""
import math

import pytest
from hypothesis import assume, example, given, settings, strategies as st, target

import calc

# B2: Нуугдсан алдааг олсон шинж чанаруудад Hypothesis-ийн хумисан сөрөг жишээг @example-ээр тогтоож,
# strict xfail тавив. Яагаад: олдсон жишээ зөвхөн .hypothesis/ (gitignore) санд хадгалагдах тул шинэ
# clone дээр санамсаргүй үүсгэлт түүнийг дахин олохгүй байж болно; @example нь ажиллуулалт бүрт
# эхэлж шалгагдана. strict=True: calc.py засагдвал XPASS болж тест улаан болно. calc.py-г засаагүй.
BUG_REASON = "НУУЦ АЛДАА: total_score нь lab 40 < x <= 50-ийг хүлээн авдаг (спец: лаб 0-40), нийлбэр 100-аас давна"
BUG = pytest.mark.xfail(strict=True, reason=BUG_REASON)

# Спецификацийн мужууд (oracle, calc.py-гийн толгойн тайлбар)
RANGES = {"att": (0, 10), "lab": (0, 40), "quiz1": (0, 10), "quiz2": (0, 10), "exam": (0, 30)}

finite = dict(allow_nan=False, allow_infinity=False)


def in_range(name):
    """Тухайн талбарын спецификацийн муж доторх утга (бүхэл ба бутархай)."""
    lo, hi = RANGES[name]
    return st.one_of(st.integers(lo, hi), st.floats(min_value=lo, max_value=hi, **finite))


def out_of_range(name):
    """Спецификацийн мужаас гадуурх утга: доод талд (lo-100 .. lo) БА дээд талд (hi .. hi+100)."""
    lo, hi = RANGES[name]
    below = st.one_of(
        st.integers(lo - 100, lo - 1),
        st.floats(min_value=lo - 100, max_value=lo, exclude_max=True, **finite),
    )
    above = st.one_of(
        st.integers(hi + 1, hi + 100),
        st.floats(min_value=hi, max_value=hi + 100, exclude_min=True, **finite),
    )
    return st.one_of(below, above)


# 5 талбарыг ЗЭРЭГ өргөн мужаас (-5..60) үүсгэх стратеги
wide = st.one_of(st.integers(min_value=-5, max_value=60), st.floats(min_value=-5, max_value=60, **finite))


def in_spec(name, value):
    lo, hi = RANGES[name]
    return lo <= value <= hi


# 1. [гаралтын олонлог] letter_grade нь 0..100-д үргэлж A-F-ийн аль нэгийг буцаана.
@given(score=st.floats(min_value=0, max_value=100, **finite))
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


# 2. [алдааны гэрээ] 0..100-аас гадуур бол letter_grade ValueError өгнө.
@given(score=st.one_of(st.floats(max_value=-1e-9, **finite), st.floats(min_value=100.000001, **finite)))
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# 3. [монотон] оноо өсөхөд үсгэн дүн муудахгүй.
ORDER = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}


@given(a=st.floats(min_value=0, max_value=100, **finite), b=st.floats(min_value=0, max_value=100, **finite))
def test_letter_grade_monotonic(a, b):
    lo, hi = sorted((a, b))
    assert ORDER[calc.letter_grade(lo)] <= ORDER[calc.letter_grade(hi)]


# 4. [муж/инвариант] gpa нь хоосон бус жагсаалтад 0..4 хооронд.
scores = st.lists(st.floats(min_value=0, max_value=100, **finite), min_size=1, max_size=20)


@given(xs=scores)
def test_gpa_between_0_and_4(xs):
    assert 0 <= calc.gpa(xs) <= 4


# 5. [метаморф] жагсаалтын дарааллыг солих, эсвэл бүхэлд нь давтах нь голчийг өөрчлөхгүй.
@given(xs=scores, data=st.data())
def test_gpa_permutation_and_duplication_invariant(xs, data):
    shuffled = data.draw(st.permutations(xs))
    assert math.isclose(calc.gpa(shuffled), calc.gpa(xs))
    assert math.isclose(calc.gpa(xs + xs), calc.gpa(xs))


# 6. [алдааны гэрээ] gpa([]) ValueError.
def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


# 7. [гаралтын олонлог + алдааны гэрээ] scholarship нь {0, 50, 70, 100}; зөрчилтэй бол 0;
#    хүчингүй gpa/credits-д ValueError.
@given(
    g=st.floats(min_value=-1, max_value=5, **finite),
    c=st.integers(min_value=-5, max_value=40),
    v=st.booleans(),
)
def test_scholarship_output_set_and_contract(g, c, v):
    if g < 0 or g > 4 or c < 0:
        with pytest.raises(ValueError):
            calc.scholarship(g, c, v)
        return
    result = calc.scholarship(g, c, v)
    assert result in {0, 50, 70, 100}
    if v:
        assert result == 0


# 8. [монотон] зөрчилгүй үед gpa эсвэл credits өсөхөд тэтгэлэг буурахгүй.
@given(
    g1=st.floats(min_value=0, max_value=4, **finite),
    g2=st.floats(min_value=0, max_value=4, **finite),
    c1=st.integers(min_value=0, max_value=40),
    c2=st.integers(min_value=0, max_value=40),
)
def test_scholarship_monotonic(g1, g2, c1, c2):
    lo_g, hi_g = sorted((g1, g2))
    lo_c, hi_c = sorted((c1, c2))
    assert calc.scholarship(lo_g, lo_c, False) <= calc.scholarship(hi_g, hi_c, False)


# 9a-9e. [алдааны гэрээ, ТАЛБАР БҮРД] нэг талбар нь мужаас гадуур (доод/дээд), бусад 4 нь мужид
#        -> total_score ValueError өгөх ёстой.
@given(att=out_of_range("att"), lab=in_range("lab"), quiz1=in_range("quiz1"),
       quiz2=in_range("quiz2"), exam=in_range("exam"))
def test_total_score_att_out_of_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# lab: B1-д доод/дээд тал нэг тестэд байсан. Нэг тест бүхэлдээ xfail болбол доод талын (lab < 0)
# гэрээ ч шалгагдахгүй болж хамралтаас raise мөр алга болсон тул B2-т хоёр талыг салгав:
# доод тал ногоон, дээд тал нь сөрөг жишээгээр тогтоосон strict xfail.
@given(att=in_range("att"), lab=out_of_range("lab").filter(lambda x: x < 0), quiz1=in_range("quiz1"),
       quiz2=in_range("quiz2"), exam=in_range("exam"))
def test_total_score_lab_below_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@BUG
@example(att=0, lab=41, quiz1=0, quiz2=0, exam=0)  # hypothesis-bug.txt-ийн хумисан сөрөг жишээ
@given(att=in_range("att"), lab=out_of_range("lab").filter(lambda x: x > 40), quiz1=in_range("quiz1"),
       quiz2=in_range("quiz2"), exam=in_range("exam"))
def test_total_score_lab_above_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(att=in_range("att"), lab=in_range("lab"), quiz1=out_of_range("quiz1"),
       quiz2=in_range("quiz2"), exam=in_range("exam"))
def test_total_score_quiz1_out_of_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(att=in_range("att"), lab=in_range("lab"), quiz1=in_range("quiz1"),
       quiz2=out_of_range("quiz2"), exam=in_range("exam"))
def test_total_score_quiz2_out_of_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(att=in_range("att"), lab=in_range("lab"), quiz1=in_range("quiz1"),
       quiz2=in_range("quiz2"), exam=out_of_range("exam"))
def test_total_score_exam_out_of_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# 10. [алдааны гэрээ, 5 талбар ЗЭРЭГ өргөн -5..60] бүгд мужид бол утга, аль нэг нь гадуур бол ValueError.
#     (Багшийн хэмжилттэй харьцуулах зорилготой: «бусад нь хүчинтэй» тохиолдол ховор.)
@BUG
@example(att=0, lab=41, quiz1=0, quiz2=0, exam=0)  # hypothesis-bug.txt-ийн хумисан сөрөг жишээ
@settings(max_examples=500)
@given(att=wide, lab=wide, quiz1=wide, quiz2=wide, exam=wide)
def test_total_score_contract_all_wide(att, lab, quiz1, quiz2, exam):
    args = dict(att=att, lab=lab, quiz1=quiz1, quiz2=quiz2, exam=exam)
    if all(in_spec(k, v) for k, v in args.items()):
        calc.total_score(**args)
    else:
        with pytest.raises(ValueError):
            calc.total_score(**args)


# 11. [муж/инвариант] total_score-ийн буцаах утга ҮРГЭЛЖ 0..100 (спецификаци).
#     Өргөн мужаас үүсгэж, ValueError өгөөгүй бүх тохиолдлыг шалгана; target() хайлтыг
#     их нийлбэр рүү жолооддог.
@BUG
@example(att=1, lab=50.0, quiz1=10.0, quiz2=10.0, exam=30)  # hypothesis-bug.txt: 101.0 > 100
@settings(max_examples=500)
@given(att=wide, lab=wide, quiz1=wide, quiz2=wide, exam=wide)
def test_total_score_always_0_to_100(att, lab, quiz1, quiz2, exam):
    try:
        total = calc.total_score(att, lab, quiz1, quiz2, exam)
    except ValueError:
        return
    target(float(total), label="total")
    assert 0 <= total <= 100


# 12. [метаморф/oracle] мужид байгаа оролтод total_score = бүрэлдэхүүний нийлбэр,
#     аль нэгийг d-ээр өсгөхөд (мужид үлдвэл) нийлбэр яг d-ээр өснө.
@given(
    att=st.integers(0, 10), lab=st.integers(0, 40), quiz1=st.integers(0, 10),
    quiz2=st.integers(0, 10), exam=st.integers(0, 30), d=st.integers(1, 10),
)
def test_total_score_additive(att, lab, quiz1, quiz2, exam, d):
    base = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert base == att + lab + quiz1 + quiz2 + exam
    assume(exam + d <= 30)
    assert calc.total_score(att, lab, quiz1, quiz2, exam + d) == base + d
