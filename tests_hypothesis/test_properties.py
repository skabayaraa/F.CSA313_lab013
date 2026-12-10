"""Хэсэг B: calc.py-гийн шинж чанарт суурилсан тестүүд (Hypothesis).

Шинж чанар бүрийн төрлийг (Лекц 13-ын каталог) тайлбарт бичсэн:
  [гаралтын олонлог] [муж/инвариант] [алдааны гэрээ] [метаморф] [монотон] [oracle/загвар]
Оролтын мужийг спецификациас ӨРГӨН авч, хүчингүй хэсэгт ValueError шаардана.
"""
import math

import pytest
from hypothesis import assume, given, settings, strategies as st, target

import calc

# Нуугдсан алдааг илрүүлсэн шинж чанарууд. calc.py-г засаагүй (лабын зорилго нь алдааг олох) тул
# xfail болгов. strict=False: №9 нь санамсаргүй үүсгэлтээс болж 20-иос ~10 удаа л унадаг.
# Сөрөг жишээг харах: pytest tests_hypothesis --runxfail
BUG = pytest.mark.xfail(reason="НУУЦ АЛДАА: total_score lab 41-50-ийг хүлээн авдаг (спец 0-40)", strict=False)

# Спецификацийн мужууд (oracle)
RANGES = {"att": (0, 10), "lab": (0, 40), "quiz1": (0, 10), "quiz2": (0, 10), "exam": (0, 30)}

finite = dict(allow_nan=False, allow_infinity=False)
# Мужаас өргөн: бүхэл ба бутархай, сөрөг ба дээд хязгаараас илүү утгууд.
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


# 9. [алдааны гэрээ, өргөн муж -5..60] total_score: аль нэг бүрэлдэхүүн мужаасаа гадуур бол ValueError,
#    бүгд мужид бол утга буцаана.
@BUG
@settings(max_examples=500)
@given(att=wide, lab=wide, quiz1=wide, quiz2=wide, exam=wide)
def test_total_score_contract(att, lab, quiz1, quiz2, exam):
    args = dict(att=att, lab=lab, quiz1=quiz1, quiz2=quiz2, exam=exam)
    if all(in_spec(k, v) for k, v in args.items()):
        calc.total_score(**args)
    else:
        with pytest.raises(ValueError):
            calc.total_score(**args)


# 10. [муж/инвариант] total_score-ийн буцаах утга ҮРГЭЛЖ 0..100 (спецификаци).
#     Өргөн мужаас үүсгээд, ValueError өгөөгүй бүх тохиолдлыг шалгана.
@BUG
@settings(max_examples=500)
@given(att=wide, lab=wide, quiz1=wide, quiz2=wide, exam=wide)
def test_total_score_always_0_to_100(att, lab, quiz1, quiz2, exam):
    try:
        total = calc.total_score(att, lab, quiz1, quiz2, exam)
    except ValueError:
        return
    # Анхны хувилбарт target байгаагүй: 20 удаа x 500 жишээнд нийлбэр 100-аас давсан
    # хүчинтэй оролт олдоогүй (0/20). target() нь хайлтыг их нийлбэр рүү жолооддог.
    target(float(total), label="total")
    assert 0 <= total <= 100


# 11. [метаморф/oracle] мужид байгаа оролтод total_score = бүрэлдэхүүний нийлбэр,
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


# 12. [алдааны гэрээ, нэг хувьсагч] бусад 4 бүрэлдэхүүн мужид, ганцыг нь -5..60-аас авна.
#     №9 нь 5-ууланг нь зэрэг өргөн мужаас авдаг тул "бусад нь хүчинтэй" тохиолдол ховор
#     (20 ажиллуулалтаас 10-д нь л алдааг олсон). Тиймээс бусдыг мужид барьж, нэгийг нь
#     -5..60 болон спецификацийн заагийн хоёр талын ойр мужаас (lo-5..lo-1, hi..hi+10) авав.
def near_bounds(lo, hi):
    return st.one_of(
        wide,
        st.integers(lo - 5, lo - 1),
        st.integers(hi + 1, hi + 10),
        st.floats(min_value=hi, max_value=hi + 10, exclude_min=True, **finite),
    )


@BUG
@settings(max_examples=300)
@given(data=st.data(), name=st.sampled_from(sorted(RANGES)))
def test_total_score_single_field_contract(data, name):
    args = {k: data.draw(st.integers(lo, hi), label=k) for k, (lo, hi) in RANGES.items()}
    args[name] = data.draw(near_bounds(*RANGES[name]), label=f"{name} (өргөн)")
    if in_spec(name, args[name]):
        calc.total_score(**args)
    else:
        with pytest.raises(ValueError):
            calc.total_score(**args)
