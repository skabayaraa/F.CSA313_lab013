# Лаб 13: Автомат тест үүсгэлт — Pynguin, Hypothesis, LLM

F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест (2026)

**Оюутан:** Э.Энхсаруул · **Оюутны код:** B232270145

```text
$ python3 --version
Python 3.12.16
$ pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

(Бүтэн гаралт: `results/env.txt`; Ubuntu 22.04.5 LTS дээр `uv`-ээр суулгасан Python 3.12 venv.)

Бай модуль: `calc.py` (`letter_grade`, `gpa`, `scholarship`, `total_score`). Модулийн толгойн docstring = спецификаци (oracle). `calc.py`-г өөрчлөөгүй (`git diff Starter HEAD -- calc.py` хоосон).

## Шинэчилсэн заавраас юу өөрчлөгдсөн бэ

Энэ репо Лаб 13-ын өмнөх хувилбарын ажил дээр үргэлжилсэн. Шинэ `starter.zip` ба зааврын ялгааг анзаарч дараах байдлаар тохируулсан:

| Өмнө | Одоо (шинэ заавар) | Энэ репод хийсэн |
|---|---|---|
| `pytest.ini` (`pythonpath = .`) | `pyproject.toml`: `pythonpath` + `--import-mode=importlib` + `[tool.mutmut]` | `pytest.ini`-г хасаж `pyproject.toml`-ыг нэмсэн (commit `Starter`, tag `Starter`) |
| `pytest-cov`-ийн нэг «Cover» тоо | `covpct.py`: Line % ба Branch %-ийг тусад нь | Бүх хамралтыг `--cov-report=json:results/cov-*.json` → `covpct.py` |
| хувилбаргүй `requirements.txt`, Python 3.10 | хувилбар тогтоосон, Python 3.11+ (Hypothesis 6.170) | Python 3.12.16 venv, `requirements.txt`-ийг яг хувилбараар нь суулгасан |
| Pynguin 120 с | 60 с, гаралтыг `tee`-ээр `results/` | Дахин ажиллуулсан |
| Hypothesis xfail `strict=False` | `@example(сөрөг жишээ)` + `xfail(strict=True)` | B2 commit |
| AI prompt README-д | `prompts/ai1.md`, `prompts/ai2.md` (AI, загвар, огноо) | C commit |
| AI давталт: mutmut | `cov-ai*-before.json` / `cov-ai*-after.json` | C commit |
| 5+ commit | Starter → A → B1 → B2 → C → дүгнэлт, ажлын явцаар | commit бүр тухайн алхмын `results/` файлтай |

```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python3 -c "import calc; print(calc.letter_grade(95))"   # A
```

---

## Хэсэг A: Pynguin — хайлтад суурилсан үүсгэлт

```bash
export PYNGUIN_DANGER_AWARE=1
pynguin --project-path . --module-name calc \
  --output-path tests_pynguin --maximum-search-time 60 2>&1 | tee results/pynguin-run.txt
pytest tests_pynguin --cov=calc --cov-branch --cov-report=term-missing \
  --cov-report=json:results/cov-pynguin.json 2>&1 | tee results/pytest-pynguin.txt
python covpct.py results/cov-pynguin.json
```

Үр дүн (`results/pytest-pynguin.txt`, `results/covpct-pynguin.txt`): **25 тест, 25 passed.**

```text
results/cov-pynguin.json: Line 37/39 = 94.9%  Branch 28/30 = 93.3%
```

| Хэмжүүр | Утга |
|---|---|
| Line | **94.9%** (37/39 мөр) |
| Branch | **93.3%** (28/30 салаа) |
| Хамрагдаагүй (Missing) | 51, 53: `scholarship`-ийн `return 100`, `return 70` |

60 секундэд Pynguin `gpa >= 3.8 and credits >= 15`, `gpa >= 3.4 and credits >= 12` нөхцөлийг зэрэг хангах оролт олоогүй. Түүний `credits` утга нь ихэвчлэн `gpa([21, 3.0])`-ийн буцаасан `0.0`, `True`, `False` байсан. Pynguin санамсаргүй хайлт хийдэг тул дахин ажиллуулахад тест ба хамралт өөр гарна. Жишээ нь `--seed 2026`-тай нэмэлт ажиллуулалт 28 тест үүсгэсэн (`results/pynguin-run-seed2026.txt`, тестүүд нь `results/pynguin-seed2026-tests.txt`; `.txt` өргөтгөлтэй тул pytest цуглуулахгүй).

### Үүссэн тестийн ажиглалт

`test_0`:
```python
var_42 = calc_.gpa(scores=[21, 3.0])
assert var_42 == pytest.approx(0.0, abs=0.01, rel=0.01)
```
21 ба 3.0 хоёулаа F (0 оноо) тул голч 0.0. Assertion нь «одоо 0.0 буцааж байна» гэдгийг л бэхэлсэн regression тест. Хүн бол F-ийн доод/дээд зааг (59.99, 60) эсвэл холимог дүн сонгох байсан.

`test_6`:
```python
var_42 = calc_.gpa(scores=[False])          # False == 0 -> F -> 0.0
var_61 = calc_.total_score(att=var_42, lab=var_42, quiz1=var_42, quiz2=var_42, exam=var_42)
assert var_61 == pytest.approx(0.0, abs=0.01, rel=0.01)
```
Нэг функцийн гаралтыг дараагийнхын оролт болгон гинжилдэг. `total_score`-ийн хүчинтэй дуудлага энэ ганц, бүх утга 0. `lab`-ийн дээд зааг (40, 41, 50) огт туршигдаагүй.

`test_8`:
```python
with pytest.raises(ValueError):
    calc_.total_score(att=1856, lab=set(), quiz1={"Оноо 0-100 ...": True, ...}, quiz2=True, exam=set())
```
`att=1856` эхний шалгалтад унаж `ValueError` гарах тул `set()`, `dict` зэрэг бусад оролт хэзээ ч ашиглагдахгүй. Мөрийг хамарсан ч бизнесийн утгагүй. `dict`-ийн түлхүүрүүд нь `calc.py`-гийн мессежүүд: Pynguin модулийн тогтмол мөрүүдийг (constant seeding) оролт болгон дахин ашигладаг.

**Хүний бичсэн тестээс ялгаа:**
- Assertion нь **regression маягийн**: тухайн мөчид код юу буцаасныг (`== 0`, `== 50`, `approx(0.0)`) бичдэг. Спецификацид юу байх ёстойг мэдэхгүй.
- Нэр нь `test_0..test_24`, хувьсагч нь `var_42`, `var_46`: юуг шалгаж байгаагаа хэлдэггүй.
- Төрлийн сэтгэлгээгүй: `scores=b"..."`, `has_violation=calc_.scholarship`, `quiz1=lambda ...`. Python-д ажилладаг ч утгагүй.
- Хамралтыг ихэсгэх зорилготой тул салаа бүрт хүрэх «хямд» оролт сонгодог, заагийн утгад (`39.99`, `40`, `41`) тусгайлан анхаардаггүй.

### Pynguin-ий `@pytest.mark.xfail(strict=True)`

Үндсэн ажиллуулалтад (`tests_pynguin/`) xfail тест үүсээгүй. `--seed 2026` ажиллуулалтад нэг гарсан (`results/pynguin-seed2026-tests.txt`, `test_26`):
```python
@pytest.mark.xfail(strict=True)
def test_26():
    var_16 = 12.271231397100856
    var_77 = calc_.scholarship(gpa_val=3.8, credits=var_16, has_violation=None)
    assert var_77 == 70
    var_84 = dict
    calc_.letter_grade(score=var_84)
```
`letter_grade(score=dict)` нь `score < 0` харьцуулалт дээр `TypeError` гаргадаг. Энэ exception-ийг `calc.py` өөрөө `raise` хийдэггүй (зөвхөн `ValueError`-ийг `raise` хийдэг) тул Pynguin түүнийг «хүлээгдсэн» гэж `pytest.raises`-ээр бичихгүй, харин тест одоогийн байдлаар унадаг гэдгийг `xfail(strict=True)`-ээр тэмдэглэсэн. Энэ нь алдаа олсон гэсэн үг биш: спецификаци оноог тоо гэж заадаг тул `dict` дамжуулбал `TypeError` гарах нь хэвийн. `strict=True` нь хэрэв ирээдүйд энэ дуудлага унахаа больвол (XPASS) тестийг улаан болгож зан төлөв өөрчлөгдсөнийг мэдэгдэнэ. Мөн `assert var_77 == 70` нь `gpa 3.8, credits 12.27` → 70 гэсэн зөв утгыг тэмдэглэсэн.

### Pynguin нуугдсан алдааг олсон уу?

**Үгүй.** 25 тест бүгд ногоон, аль нь ч спецификацитай зөрчилдсөн зан төлөвийг «алдаа» гэж тэмдэглээгүй. Pynguin-д oracle байхгүй, assertion бүр одоогийн кодын гаралтыг бичдэг тул код буруу утга буцаасан ч түүнийг «зөв» гэж хадгалах байсан. Энэ ажиллуулалтад `total_score`-ийг хүчинтэй оролтоор зөвхөн бүх утга 0 үед дуудсан (`test_6`), seed 2026-д хамгийн ихдээ 8.0 нийлбэртэй (`assert var_70 == pytest.approx(8.0)`) тул 40 < lab ≤ 50 муж огт туршигдаагүй, алдаатай утгыг «зөв» гэж assert хийсэн тест ч гараагүй. Хамралт 94.9% / 93.3% өндөр байгаа нь салаа бүр ажилласан гэсэн үг л, тухайн салааны нөхцөлийн тоо (`lab > 50` ↔ спец 40) спецификацитай таарч байгааг батлахгүй.

---

## Хэсэг B: Hypothesis — шинж чанарт суурилсан тест

`tests_hypothesis/test_properties.py`: **12 шинж чанар (17 тест функц), 6 өөр төрөл.**

| № | Шинж чанар | Төрөл | Үүсгэх муж |
|---|---|---|---|
| 1 | `letter_grade` ∈ {A,B,C,D,F} | гаралтын олонлог | 0..100 |
| 2 | 0..100-аас гадуур → `ValueError` | алдааны гэрээ | <0, >100 |
| 3 | оноо өсөхөд үсгэн дүн муудахгүй | монотон | 0..100 хос |
| 4 | `0 ≤ gpa ≤ 4` | муж/инвариант | 1-20 урттай жагсаалт |
| 5 | дарааллыг сольж, давтахад `gpa` өөрчлөгдөхгүй | метаморф | жагсаалт + permutation |
| 6 | `gpa([])` → `ValueError` | алдааны гэрээ | — |
| 7 | `scholarship` ∈ {0,50,70,100}, зөрчилтэй → 0, хүчингүй → `ValueError` | гаралтын олонлог + алдааны гэрээ | gpa -1..5, credits -5..40 |
| 8 | gpa, credits өсөхөд тэтгэлэг буурахгүй | монотон | 0..4, 0..40 |
| 9 | `total_score`: **ТАЛБАР БҮРД** нэг нь мужаас гадуур, бусад 4 нь мужид → `ValueError` (6 тест: `att`, `lab` доод, `lab` дээд, `quiz1`, `quiz2`, `exam`) | алдааны гэрээ | гадуурх талбар: `lo-100..lo` **ба** `hi..hi+100` (бүхэл + бутархай); бусад: специйн муж |
| 10 | `total_score`: 5 талбарыг **зэрэг** өргөн мужаас: бүгд мужид → утга, аль нэг нь гадуур → `ValueError` | алдааны гэрээ | 5-уулаа -5..60 |
| 11 | `total_score` үргэлж 0..100 (+ `target()`) | муж/инвариант | 5-уулаа -5..60 |
| 12 | мужид: нийлбэртэй тэнцүү, `exam`-ийг d-ээр өсгөхөд d-ээр өснө | метаморф / oracle | специйн муж |

### B1: унасан гаралт ба хумисан сөрөг жишээ

```bash
pytest tests_hypothesis 2>&1 | tee results/hypothesis-bug.txt
```

Эхний ажиллуулалт (`results/hypothesis-bug.txt`): **3 failed, 13 passed.** (B1 хувилбарт `lab`-ийн доод/дээд тал нэг тестэд байсан тул 16 тест.) Hypothesis-ийн хамгийн жижиг (shrink хийсэн) сөрөг жишээнүүд:

```text
FAILED test_total_score_lab_out_of_range_raises
E       Failed: DID NOT RAISE <class 'ValueError'>
E       Failing test case: test_total_score_lab_out_of_range_raises(
E           att=0,  # or any other generated value
E           lab=41,
E           quiz1=0,  # or any other generated value
...
FAILED test_total_score_contract_all_wide
E           Failing test case: test_total_score_contract_all_wide(att=0, lab=41, quiz1=0, quiz2=0, exam=0)
FAILED test_total_score_always_0_to_100
E       assert 101.0 <= 100
E       Failing test case: test_total_score_always_0_to_100(att=1, lab=50.0, quiz1=10.0, quiz2=10.0, exam=30)
E       Highest target score: 107.7  (label='total')
```

**Алдааг спецификацитай харьцуулбал.** Спецификацид «лаб 0-40; гадуур бол `ValueError`; буцаах утга ҮРГЭЛЖ 0-100» гэж заасан. Код нь `if lab < 0 or lab > 50` гэж шалгадаг тул 40 < lab ≤ 50 хүчингүй оролт хүлээн авагдаж, хоёр шинж чанар зэрэг зөрчигдөнө:
1. **Алдааны гэрээ:** `total_score(0, 41, 0, 0, 0)` нь `ValueError` өгөх ёстой ч 41 буцаана. Hypothesis бусад талбарыг «ямар ч утга байсан унана» гэж тэмдэглээд (`# or any other generated value`) `lab`-ийг яг заагаас 1-ээр илүү 41 хүртэл хумисан, өөрөөр хэлбэл алдааг ганц талбар руу шууд зааж өгсөн.
2. **0..100 инвариант:** специйн дээд хязгаарын нийлбэр 10+40+10+10+30 = 100 боловч лаб 50 хүртэл орох тул 110 хүртэл гарна. Хамгийн жижиг жишээ `total_score(1, 50, 10, 10, 30) = 101`: 100-г давах хамгийн бага илүүдэл.

Алдааны мессеж нь өөрөө «Лаб 0-40 хооронд» гэж зөв бичигдсэн, зөвхөн нөхцөлийн тоо буруу. Бусад 4 талбарын гэрээ (доод, дээд тал) ногоон: тэдгээрт алдаа байхгүй.

### Өргөн муж хангалттай юу: найдвартай байдлын хэмжилт

B1 хувилбарын алдаа илрүүлсэн 3 тестийг шинэ `.hypothesis` сантайгаар олон удаа ажиллуулсан (`results/hypothesis-reliability.txt`):

| Шинж чанар | Алдааг олсон |
|---|---|
| №9 `lab`: нэг талбар гадуур, бусад нь мужид | **30/30** |
| №10 5 талбар зэрэг -5..60 | **13/30** |
| №11 0..100, `target()`-тэй | **30/30** |

Багшийн хэмжилттэй (5 талбарыг зэрэг өргөн мужаас — 30-аас 12) бараг ижил гарсан. Шалтгаан: таван санамсаргүй утга зэрэг үүсэхэд «бусад 4 нь хүчинтэй» тохиолдол ховор, тиймээс `lab` 41..50 болох нь бусад талбарын эхний шалгалтад «далдлагддаг». Талбар бүрийг тусад нь, бусдыг нь мужид барьж шалгах нь алдааг заавал олдог. Hypothesis бүхэл тооны мужийн заагийн утгыг (`hi+1 = 41`) түрүүлж туршдаг нь бас тусалсан. Шинж ногоон байх нь алдаагүйн баталгаа биш: №10 30-аас 17 удаа ногоон гарсан.

### B2: `@example` + `xfail(strict=True)`-ээр тогтоох

Олдсон сөрөг жишээ зөвхөн `.hypothesis/` санд (gitignore) хадгалагдах тул багшийн шинэ clone дээр санамсаргүй үүсгэлт №10-ыг 30-аас 17 удаа олохгүй. Тиймээс:

```python
BUG = pytest.mark.xfail(strict=True, reason="НУУЦ АЛДАА: total_score нь lab 40 < x <= 50-ийг хүлээн авдаг ...")

@BUG
@example(att=0, lab=41, quiz1=0, quiz2=0, exam=0)          # №9 lab дээд тал, №10
@BUG
@example(att=1, lab=50.0, quiz1=10.0, quiz2=10.0, exam=30)  # №11
```

`@example` нь ажиллуулалт бүрт эхэлж шалгагдах тул тест үргэлж унаж, xfail болно. `strict=True` тул `calc.py` засагдвал XPASS болж тест улаан болно, тэгэхэд маркерыг авна. `calc.py`-г засаагүй.

**B2-ын нэмэлт засвар (хамралтын ажиглалт).** Эхлээд `lab`-ийн доод ба дээд талыг шалгадаг нэг тестэд `@BUG` тавихад хамралтаас `calc.py`-гийн 63-р мөр (`raise ValueError("Лаб 0-40 хооронд")`) алга болсон: тест `@example` дээр шууд унаж, `lab < 0` эсвэл `lab > 50` утгад хүрэхгүй болсон. Өөрөөр хэлбэл xfail нь доод талын гэрээг ч далдалсан. Иймээс `lab`-ийг доод тал (ногоон) ба дээд тал (strict xfail) гэж хоёр тест болгосон.

```bash
pytest tests_hypothesis --cov=calc --cov-branch --cov-report=term-missing \
  --cov-report=json:results/cov-hypothesis.json 2>&1 | tee results/pytest-hypothesis.txt
python covpct.py results/cov-hypothesis.json
```

Үр дүн (`results/pytest-hypothesis.txt`): **14 passed, 3 xfailed.**

```text
results/cov-hypothesis.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%
```

---

## Хэсэг C: LLM — хоёр AI-гийн уралдаан

| | AI 1 | AI 2 |
|---|---|---|
| AI туслах, загвар | Claude Opus 5.5 (Anthropic) | Claude Haiku 5.5 (Anthropic) |
| Огноо | 2026-12-10 | 2026-12-10 |
| Харсан файл | зөвхөн `calc.py` (шинэ контекст) | зөвхөн `calc.py` (шинэ контекст) |
| Prompt-ын бүртгэл | `prompts/ai1.md` | `prompts/ai2.md` |
| Хавтас | `tests_ai1/` | `tests_ai2/` |

Хоёуланд нь ижил prompt өгсөн (лабын жишээ prompt + «тестийг өөрөө бүү ажиллуул»). Түүхий файлуудыг засваргүйгээр commit хийсэн (`git log`: «C: хоёр AI-гийн түүхий тест, засваргүй», commit `16c7d4c`), засварыг тусад нь commit хийсэн (`ce13b7a`).

### 1-р үе: түүхий гаралт

| | AI 1 (Opus) | AI 2 (Haiku) |
|---|---|---|
| Тест (parametrize задарсан) | 118 | 66 |
| Түүхий `pytest` (`results/pytest-ai1-raw.txt`, `pytest-ai2-raw.txt`) | 111 passed, **7 failed** | 65 passed, **1 failed** |

### Улаан тест бүрийн ангилал (спецификацитай тулгасан)

Спецификаци: «лаб 0-40 ... гадуур бол ValueError. Буцаах утга ҮРГЭЛЖ 0-100». Код: `calc.py:62` `if lab < 0 or lab > 50:`.

| Тест | Алдааны мөр | Аль нь буруу | Юу хийсэн |
|---|---|---|---|
| AI 1 `test_total_score_out_of_range_raises[0-40.01-0-0-0]` | `tests_ai1/test_calc_ai1.py:210: Failed: DID NOT RAISE <class 'ValueError'>` | **Код** (lab 40.01 > 40 тул спец ёсоор `ValueError`) | Устгаагүй, `pytest.param(..., marks=BUG)`, `BUG = xfail(strict=True)` |
| AI 1 `...[0-41-0-0-0]` | `test_calc_ai1.py:210: DID NOT RAISE` | **Код** | strict xfail |
| AI 1 `...[0-45-0-0-0]` | `test_calc_ai1.py:210: DID NOT RAISE` | **Код** | strict xfail |
| AI 1 `...[0-50-0-0-0]` | `test_calc_ai1.py:210: DID NOT RAISE` | **Код** | strict xfail |
| AI 1 `test_total_score_never_exceeds_100[41]` | `test_calc_ai1.py:222: AssertionError: total_score 0-100 гадуур утга буцаалаа: 101` | **Код** (ҮРГЭЛЖ 0-100 зөрчигдсөн) | `@BUG` strict xfail |
| AI 1 `test_total_score_never_exceeds_100[45]` | `test_calc_ai1.py:222: ... буцаалаа: 105` | **Код** | strict xfail |
| AI 1 `test_total_score_never_exceeds_100[50]` | `test_calc_ai1.py:222: ... буцаалаа: 110` | **Код** | strict xfail |
| AI 2 `test_total_score_out_of_range_raises[0-41-0-0-0]` | `tests_ai2/test_calc_ai2.py:163: Failed: DID NOT RAISE <class 'ValueError'>` | **Код** | strict xfail |

**Hallucination (AI-гийн хүлээлт спекийг зөрчсөн) улаан тест: 0.** Унасан 8 тест бүгд кодын алдаанаас болсон тул ЗАСААГҮЙ, ХАСААГҮЙ: устгавал олдсон алдааг нууна. `strict=True` тул `calc.py` засагдвал XPASS болж улаан гарна. Хүлээгдэж буй утга бүрийг (жишээ нь `gpa([95, 85, 75, 65, 55]) == 2.0`, `total_score(9.5, 39.5, 9.5, 9.5, 29.5) == 97.5`) гараар шалгахад зөв гарсан. Улаан болоогүй ч анхаарах «далд» сул талууд:

1. **AI 2-ын буруу дүгнэлт (2-р үе).** Haiku: «`lab >= 50` мутантыг алах цорын ганц оролт lab=50, спецификацийн дагуу татгалзах тест нь мутантыг алахгүй» гэж бичээд тест нэмээгүй. Энэ буруу: `total_score(0, 50, 0, 0, 0)`-д `ValueError` шаардсан strict xfail тест мутант дээр XPASS болж унах тул мутантыг алдаг. Нотолгоо: AI 1-ийн `[0-50-0-0-0]` тест яг ийм бөгөөд AI 1 107/107, AI 2-т энэ мутант амьд үлдсэн (`results/mutmut-tests_ai2-after.txt`).
2. **Тавтологийн шалгалт.** AI 2 `test_total_score_stays_within_zero_to_hundred`, AI 1 `test_total_score_result_within_0_100` нь зөвхөн хүчинтэй оролтоор «0..100 дотор» гэж шалгадаг. Специйн муждаа нийлбэр хамгийн ихдээ 100 тул алдаа байсан ч үргэлж ногоон. (AI 1 тусдаа `never_exceeds_100[41,45,50]` тестээр нөхсөн.)
3. **Хэрэгжүүлэлтэд хэт уягдсан тест (2-р үе).** Мутант алахын тулд хоёулаа алдааны мессежийг үг үсгээр нь шалгасан (`str(exc) == "Ирц 0-10 хооронд"`, `match="^…$"`). Мессеж спецификацид байхгүй тул эмзэг тест. AI 1 үүнийгээ тайлбартаа тэмдэглэсэн, AI 2 тэмдэглээгүй. Тестүүдийг үлдээсэн.

### Хэмжүүрээр давтах (2-р үе)

```bash
pytest tests_ai1/test_calc_ai1.py --cov=calc --cov-branch --cov-report=term-missing \
  --cov-report=json:results/cov-ai1-before.json      # өмнө: зөвхөн 1-р үеийн файл
pytest tests_ai1 --cov=calc --cov-branch --cov-report=term-missing \
  --cov-report=json:results/cov-ai1-after.json       # дараа: 1-р + 2-р үе (ai2 мөн адил)
python covpct.py results/cov-ai1-before.json         # ...
```

1-р үеийн хамралт хоёулаа 100% / 100% тул term-missing-ийн Missing багана хоосон: AI-д хэлэх дутуу мөр байгаагүй. Тиймээс хамралтын оронд илүү хатуу хэмжүүр болох **mutmut-ийн амьд мутантын жагсаалтыг** (`results/mutmut-tests_ai*-before.txt`) AI бүрд өгч нэмэлт тест бичүүлсэн (`*_iter2.py`, prompt нь `prompts/ai*.md`-д).

| | AI 1 өмнө | AI 1 дараа | AI 2 өмнө | AI 2 дараа |
|---|---|---|---|---|
| `pytest` (`results/pytest-ai*-before/after.txt`) | 111 p, 7 xf | 134 p, 7 xf | 65 p, 1 xf | 84 p, 1 xf |
| Line (`covpct.py`) | 39/39 = 100.0% | 39/39 = 100.0% | 39/39 = 100.0% | 39/39 = 100.0% |
| Branch (`covpct.py`) | 30/30 = 100.0% | 30/30 = 100.0% | 30/30 = 100.0% | 30/30 = 100.0% |
| Мутант алагдсан (/107) | 82 | **107** | 80 | **106** |

Хамралт өөрчлөгдөөгүй ч mutation score өссөн нь хамралт тестийн хүчийг хэмждэггүйг харуулна. Амьд үлдсэн мутантуудын ихэнх нь зөвхөн алдааны мессежийг өөрчилдөг (спецификацийн хувьд эквивалент). AI 2-ын илүү 2 мутант (`lab >= 50`, `lab > 51`) нь нуугдсан алдааны зааг дээр байсан бөгөөд `lab > 51`-ийг алж, `lab >= 50`-ийг дээрх буруу дүгнэлтээсээ болж алаагүй.

### AI нуугдсан алдааг олсон уу?

**Тийм, хоёулаа олсон.** AI 1: 7 тест (lab 40.01, 41, 45, 50 → `ValueError` гарахгүй; нийлбэр 101/105/110). AI 2: 1 тест (lab 41). Энэ нь спецификацийг өгсөн учраас л боломжтой: AI тест бичихдээ docstring-ийн «лаб 0-40», «ҮРГЭЛЖ 0-100»-г oracle болгож, кодоос хамааралгүй хүлээгдэх утгыг гаргасан. Зөвхөн кодыг өгсөн бол AI «код юу хийж байна»-аас тест бичих (Pynguin шиг regression тест) байсан тул `lab > 50`-ийг зөв гэж үзэх байсан. AI 1 зааг бүрийн хоёр талыг (40.01, 41, 45, 50, 51) болон «үргэлж ≤100» инвариантыг тусад нь шалгасан тул илүү олон тест унасан, AI 2 нэг цэг (41) л шалгасан.

---

## Харьцуулалт ба дүгнэлт

Нуугдсан алдаа: `total_score`-д `if lab < 0 or lab > 50` (`calc.py:62`; спец: лаб 0-40). 40 < lab ≤ 50 хүчингүй оролт хүлээн авагдаж, нийлбэр 110 хүртэл гарна.

| Арга | Line % | Branch % | Нуугдсан алдааг олсон уу? |
|---|---|---|---|
| Pynguin (60 с, 25 тест) | 94.9 | 93.3 | **Үгүй**: 25 тест ногоон; oracle байхгүй, одоогийн зан төлөвийг бичдэг |
| Hypothesis (12 шинж чанар, 17 тест) | 100.0 | 100.0 | **Тийм**: `total_score(0, 41, 0, 0, 0)` `ValueError` өгөхгүй; `total_score(1, 50, 10, 10, 30) = 101`. Талбар бүрийн гэрээ 30/30, 5 талбар зэрэг өргөн 13/30 |
| AI 1 (Claude Opus 5.5, давталтын дараа) | 100.0 | 100.0 | **Тийм**: 7 тест (lab 40.01/41/45/50, нийлбэр > 100) |
| AI 2 (Claude Haiku 5.5, давталтын дараа) | 100.0 | 100.0 | **Тийм**: 1 тест (lab 41) |

Тоонуудын эх сурвалж: `results/cov-pynguin.json`, `cov-hypothesis.json`, `cov-ai1-after.json`, `cov-ai2-after.json` (жишээ нь `python covpct.py results/cov-ai1-after.json`).

Бүх багц нийлээд (`results/all-final.txt`): `pytest` → **257 passed, 11 xfailed**, line/branch 100%.

### Нэмэлт (сонголт 1): mutation шүүлтүүр

`bash tools/mutmut_suite.sh tests_pynguin $PWD/results/mutmut-tests_pynguin.txt` (бусад багц мөн адил): `calc.py`-г тухайн багц дангаараа хэдэн мутант алахыг mutmut 3.10.0-аар хэмжинэ (107 мутант). Скрипт нь `calc.py` ба нэг багцыг түр хавтсанд хуулж, `pyproject.toml`-ын `[tool.mutmut]`-тэй ижил тохиргоог (`pytest_add_cli_args_test_selection` = тухайн багц) тавина, ингэснээр багц бүрийг `pyproject.toml`-ыг гараар солихгүйгээр хэмждэг.

| Багц | Алагдсан | Score | Амьд үлдсэн гол мутантууд | Файл |
|---|---|---|---|---|
| Pynguin | 45 | 42.1% | заагийн `>=`/`>` (90, 70, 60, 3.8, 15, 12...), `return 100` → `101`, `+` → `-`, `* len` | `results/mutmut-tests_pynguin.txt` |
| Hypothesis | 57 | 53.3% | алдааны мессеж (25), үсгэн дүнгийн зааг (`>= 90` → `> 90`), `scholarship`-ийн `and` → `or`, `lab >= 50`, `lab > 51` | `results/mutmut-tests_hypothesis.txt` |
| AI 1, 1-р үе → 2-р үе | 82 → 107 | 76.6% → 100% | (1-р үе) мессеж 25 | `results/mutmut-tests_ai1-before/after.txt` |
| AI 2, 1-р үе → 2-р үе | 80 → 106 | 74.8% → 99.1% | (2-р үе) `lab >= 50` | `results/mutmut-tests_ai2-before/after.txt` |

Хамралтын хүснэгттэй **зөрж байна**: Hypothesis болон AI-уудын багц бүгд 100/100 хамралттай боловч mutation score 53%-100% хооронд хэлбэлзэнэ. Pynguin-ий assertion цөөн, `total_score`-ийг зөвхөн бүх утга 0 үед дууддаг тул `+` → `-` хүртэл амьд үлдсэн. Hypothesis-ийн бага оноо хоёр шалтгаантай: (1) санамсаргүй float яг 90.0, 3.8 зэрэг заагийн цэгт бараг буудаггүй тул `>=` → `>` мутант амьд үлддэг (Хэсэг B-ийн «заагийн ойр мужийг жинлэх» сургамжтай ижил); (2) мессежийн мутантыг шинж чанар шалгадаггүй (мессеж спецификацид байхгүй). Мөн `lab >= 50`, `lab > 51` мутант нь алдааны мужийг өөрчилдөггүй: `@example(lab=41)` тэдгээр дээр ч унаж xfail хэвээр тул «амьд». strict xfail нь алдааг засах өөрчлөлтийг л барьдаг, алдааг нэмэгдүүлэх өөрчлөлтийг барьдаггүй гэдгийг харуулж байна.

### Дүгнэлт

1. Pynguin хүний оролцоогүйгээр 60 секундэд 94.9% line, 93.3% branch хамралттай 25 тест үүсгэсэн боловч oracle байхгүй тул assertion бүр одоогийн зан төлөвийг бичсэн regression тест болж, нуугдсан алдааг олоогүй. 2. Hypothesis нь спецификацийг шинж чанар болгож бичих хүний ажил шаарддаг ч алдааг олж, shrinking-ээр хамгийн жижиг сөрөг жишээг (`lab=41`, `total_score(1, 50, 10, 10, 30) = 101`) шууд өгсөн. 3. Гэхдээ үүсгэгчийн тархалт шийдвэрлэх нөлөөтэй: таван талбарыг зэрэг өргөн мужаас авсан гэрээ 30-аас 13 удаа л олсон бол талбар бүрийг тусад нь, бусдыг нь мужид барьж шалгахад 30/30 олсон. 4. LLM-үүд docstring-ийн спецификацийг oracle болгож, заагийн утгуудыг системтэй сонгосон тул хоёулаа алдааг эхний оролдлогоор олсон, Opus нь зааг бүрийн хоёр талыг шалгаж Haiku-аас илүү нарийн байсан. 5. Тэд спекийг зөрчсөн тест бичээгүй ч тавтологийн «0-100» шалгалт, хэрэгжүүлэлтэд уягдсан мессеж тест, «энэ мутантыг алах боломжгүй» гэх буруу дүгнэлт зэрэг далд алдаа гаргасан тул гаралтыг заавал хүн хянах шаардлагатай. 6. Хамралт өндөр байх нь алдаа олдоно гэсэн үг биш: Pynguin 95% line хамралттай байж алдааг олоогүй, 100/100 хамралттай гурван багцын mutation score 53%-100% хооронд хэлбэлзсэн. 7. Учир нь нуугдсан алдаа салаанд биш, нөхцөлийн тоонд (`50` ↔ `40`) байсан тул хоёр салааг хоёуланг нь хамарсан ч 40 < lab ≤ 50 мужийг туршихгүй бол илрэхгүй; Лекц 9, 11-ийн хэлснээр хамралт нь кодын аль хэсэг ажилласныг, mutation score нь тест өөрчлөлтийг барьж чадах эсэхийг хэмждэг бөгөөд энд сүүлийнх нь тестийн чанарыг илүү үнэн харуулсан. 8. Мөн xfail нь хамралт, mutation хоёуланг нь далдалж болохыг (B2-т `lab`-ийн доод талын гэрээ алга болсон) анзаарсан. 9. Иймээс тестгүй хуучин кодыг refactor хийхийн өмнө Pynguin-оор regression хамгаалалт үүсгэж, инвариант, муж, мөнгөний тооцоо зэрэг эрсдэлтэй логикт Hypothesis-ийн шинж чанар нэмнэ. 10. Спецификаци нь тодорхой жижиг модульд LLM-ээр эхний багцыг бичүүлж, mutation score-оор давтаж, хүнээр хянах нь хамгийн хурдан бөгөөд үр дүнтэй байсан.

---

## Repo-гийн бүтэц

```text
calc.py                                 # бай модуль (өөрчлөгдөөгүй)
requirements.txt, pyproject.toml, covpct.py, .gitignore   # starter
tests_pynguin/test_calc.py              # A: Pynguin-ий үүсгэсэн 25 тест (засаагүй)
tests_hypothesis/test_properties.py     # B: 12 шинж чанар, 17 тест
tests_ai1/test_calc_ai1.py              # C: AI 1, 1-р үе (+ strict xfail засвар)
tests_ai1/test_calc_ai1_iter2.py        # C: AI 1, 2-р үе
tests_ai2/test_calc_ai2.py, test_calc_ai2_iter2.py
prompts/ai1.md, prompts/ai2.md          # C: prompt-ын бүртгэл
tools/mutmut_suite.sh                   # нэг багцын mutation score
results/                                # бүх ажиллуулалтын гаралт (README-ийн тоонуудын эх сурвалж)
```

Шалгах: `git clone https://github.com/skabayaraa/F.CSA313_lab013.git && cd F.CSA313_lab013 && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt && pytest` → бүгд ногоон, 11 xfailed.
