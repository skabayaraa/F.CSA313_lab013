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
