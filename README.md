# model-parts

Покупные детали для 3D-моделей на [build123d](https://github.com/gumyr/build123d): платы, питание, разъёмы, приводы. Одна деталь — одна функция, которая возвращает тело. Размеры в миллиметрах.

```sh
uv add "model-parts @ git+https://github.com/aadegtyarev/model-parts"
uv run python -m pydoc model_parts.boards   # что есть и откуда размеры
```

```python
from model_parts.boards import uno_q
from model_parts.connectors import xh_pair
```

Крепёж и подшипники здесь не повторяются: они есть в [bd_warehouse](https://github.com/gumyr/bd_warehouse).

## Насколько верить размерам

Описание детали начинается с надёжности: `[обмер]`, `[паспорт]`, `[чертёж продавца]`, `[типовой модуль]` или `[принято]`. Что они значат, сказано в `model_parts/__init__.py`. **Ни одна деталь пока не измерена**, поэтому в [model-assembly-checker](https://github.com/aadegtyarev/model-assembly-checker) объявляйте их так:

```python
Body(material="bought_generic", made="bought", measured=False)
```

Тогда проверка возьмёт запас на неизвестный размер.

## Как добавить или уточнить деталь

- Функция без обязательных аргументов, ось и ноль описаны: платы лежат, низ платы z = 0, детали сверху.
- В описании: надёжность, источник, что принято и что не нарисовано. Неизвестный размер не выдумывайте: берите с запасом и пишите «принято».
- Измерили купленную деталь — поправьте размер и поставьте `[обмер]` с датой.
- Проверка: `uv run python -m unittest discover -s tests -t .`

Размеры собраны в проекте «Шарик» (`specs/architecture/parts.md`) на 26.12.2026.
