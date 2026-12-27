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

## Соединения печатных деталей

`model_parts.joints` строит обе половины соединения из одних размеров, чтобы зазор не забыли с одной стороны: штифт с гнездом, бортик крышки, вкладыш с карманом, кнопка, ось петли, стойка под саморез.

```python
from build123d import Pos
from model_parts.joints import pin

# lid и box — ваши детали
peg = pin(4, 6, gap=0.65)         # Ø4, длина 6, зазор 0,65 на сторону
lid = lid + Pos(10, 10, 5) * peg.part
box = box - Pos(10, 10, 5) * peg.cut
```

Зазор берите не меньше `required_mm` из ответа `agent3d check`: для двух деталей из PETG размером 40×30 мм он 0,62. **Соединения ещё не печатали:** начните с пробы. Идея и часть размеров взяты из [Amagine3D](https://github.com/amagine-ai/Amagine3D) (Apache 2.0).

## Насколько верить размерам

Описание детали начинается с надёжности: `[обмер]`, `[паспорт]`, `[чертёж продавца]`, `[типовой модуль]` или `[принято]`. Что они значат, сказано в `model_parts/__init__.py`. **Ни одна деталь пока не измерена**, поэтому в [agent3d](https://github.com/aadegtyarev/agent3d) объявляйте их так:

```python
Body(material="bought_generic", made="bought", measured=False)
```

Тогда проверка возьмёт запас на неизвестный размер.

## Как добавить или уточнить деталь

- Функция без обязательных аргументов, ось и ноль описаны: платы лежат, низ платы z = 0, детали сверху.
- В описании: надёжность, источник, что принято и что не нарисовано. Неизвестный размер не выдумывайте: берите с запасом и пишите «принято».
- Измерили купленную деталь — поправьте размер и поставьте `[обмер]` с датой.
- Проверка: `uv run python -m unittest discover -s tests -t .`

Размеры собраны 26.12.2026.

## Лицензия

[Apache-2.0](LICENSE): детали можно вставлять в свои модели, в том числе закрытые. Часть соединений в `joints.py` переработана из Amagine3D, его лицензия — в [`licenses/`](licenses/Amagine3D-Apache-2.0.txt).
