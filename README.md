# Лаб 13: Автомат тест үүсгэлт — Pynguin, Hypothesis, LLM

F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест (2026)

Бай модуль: `calc.py` (`letter_grade`, `gpa`, `scholarship`, `total_score`). Модулийн толгойн docstring = спецификаци (oracle). `calc.py`-г өөрчлөөгүй: гурван арга нуугдсан алдааг олох эсэхийг л харна.

## Орчин

`results/env.txt`:

```text
Ubuntu 22.04.5 LTS, Python 3.10.12
pytest 8.4.2, pytest-cov 7.1.0, hypothesis 6.168.5, pynguin 0.48.0, mutmut 3.10.0
python3 -c "import calc; print(calc.letter_grade(95))"  ->  A
```

```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
```

---

## Хэсэг A: Pynguin — хайлтад суурилсан үүсгэлт

```bash
export PYNGUIN_DANGER_AWARE=1
pynguin --project-path . --module-name calc --output-path tests_pynguin --maximum-search-time 120
pytest tests_pynguin -q
pytest tests_pynguin --cov=calc --cov-report=term --cov-branch
```

pytest нь тестийн хавтсыг `sys.path`-д нэмдэг ч repo-гийн үндсийг нэмдэггүй тул `tests_pynguin/test_calc.py` дахь `import calc` нь `ModuleNotFoundError` өгнө. Үүнийг `pytest.ini`-д `pythonpath = .` нэмж зассан.

Үр дүн (`results/pynguin-coverage.txt`): **22 тест, 22 passed.**

| Хэмжүүр | Утга |
|---|---|
| Line | **94.9%** (37/39 мөр) |
| Branch | **93.3%** (28/30 салаа) |
| Хамрагдаагүй | 51, 53: `scholarship`-ийн `return 100`, `return 70` |

120 секундэд Pynguin `gpa >= 3.8 and credits >= 15`, `gpa >= 3.4 and credits >= 12` гэсэн хоёр тоон нөхцөлийг зэрэг хангах оролт олж чадаагүй. Түүний үүсгэсэн `credits` нь ихэвчлэн `False`, `0.0`, эсвэл `scholarship`/`gpa`-ийн буцаасан утга байсан. Pynguin санамсаргүй хайлт хийдэг тул ажиллуулалт бүрийн үр дүн өөр: өмнөх туршилтын ажиллуулалтад (Python 3.13) 26 тест, 100%/100% гарсан.

### Үүссэн тестийн ажиглалт

`test_0`:
```python
var_8 = calc_.gpa(scores=b")V")
assert var_8 == pytest.approx(1.5, abs=0.01, rel=0.01)
```
`bytes`-ийг давтахад бүхэл тоонууд гарна: `)` = 41 → F (0), `V` = 86 → B (3), голч 1.5. Тест нь «bytes дамжуулахад 1.5 буцаана» гэдгийг бичиж авсан. Спецификаци оноонуудын жагсаалт гэж заадаг тул хүн ийм тест бичихгүй. Энэ нь утга нь яагаад 1.5 болохыг тайлбарлахгүй, зөвхөн одоогийн гаралтыг бэхэлдэг.

`test_1` / `test_17`:
```python
var_8 = calc_.gpa(scores={True, 2})          # {1, 2} -> F, F -> 0.0
var_41 = calc_.scholarship(gpa_val=var_8, credits=var_8, has_violation=var_8)
assert var_41 == 0
var_53 = calc_.total_score(att=var_41, lab=False, quiz1=var_41, quiz2=var_41, exam=var_8)
assert var_53 == pytest.approx(0.0, abs=0.01, rel=0.01)
```
Нэг функцийн гаралтыг дараагийнхын оролт болгон гинжилдэг. `total_score`-ийг зөвхөн 0-ээр дуудсан тул `lab`-ийн дээд зааг огт туршигдаагүй.

`test_14`:
```python
calc_.total_score(att=100, lab=var_41, quiz1=var_41,
                  quiz2=complex(1040.7318442, 2181.690757), exam=var_8)
```
`att=100` эхний шалгалтад унаж `ValueError` гаргадаг тул `complex` зэрэг бусад оролт хэзээ ч ашиглагдахгүй. Мөрийг хамарсан ч бизнесийн утга агуулаагүй.

**Хүний бичсэн тестээс ялгаа:**
- Assertion нь **regression маягийн**: тухайн мөчид код юу буцаасныг (`== 0`, `== 50`, `approx(1.5)`) бичиж авдаг. Спецификацид юу байх ёстойг мэдэхгүй.
- Нэр нь `test_0..test_21`, хувьсагч нь `var_8`, `var_41`. Юуг шалгаж байгаагаа хэлдэггүй.
- Төрлийн сэтгэлгээгүй: `scores=b")V"`, `{True, 2}`, `credits=calc_.letter_grade`, `has_violation=abs`. Python-д `True == 1` учир ажилладаг ч утгагүй.
- Хамралтыг ихэсгэх зорилготой тул салаа бүрт хүрэх «хямд» оролт сонгодог. Заагийн утга (`39.99`, `40`, `41`)-д тусгайлан анхаардаггүй.

### Pynguin нуугдсан алдааг олсон уу?

**Үгүй.** 22 тест бүгд ногоон, аль нь ч спецификацитай зөрчилдсөн зан төлөвийг «алдаа» гэж тэмдэглээгүй. Pynguin-д oracle байхгүй, assertion бүр нь одоогийн кодын гаралтыг бичиж авдаг тул код буруу утга буцаасан ч `assert var == <буруу утга>` гэж «зөв» болгон хадгална. Хамралт өндөр байгаа нь салаа бүр ажилласан гэсэн үг л, тухайн салааны доторх утгын муж спецификацитай таарч байгааг батлахгүй. Тиймээс нуугдсан алдаа Pynguin-ий ногоон тестийн цаана үлдэх боломжтой (Хэсэг B-д шалгана).
