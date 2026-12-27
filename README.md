# model-parts

Bought parts for 3D models in [build123d](https://github.com/gumyr/build123d): boards, power, connectors, drives. One part is one function that returns a body. Sizes in millimetres.

```sh
uv add "model-parts @ git+https://github.com/aadegtyarev/model-parts"
uv run python -m pydoc model_parts.boards   # what there is and where the sizes come from
```

```python
from model_parts.boards import uno_q
from model_parts.connectors import xh_pair
```

Fasteners and bearings are not repeated here: [bd_warehouse](https://github.com/gumyr/bd_warehouse) has them.

## Joints of printed parts

`model_parts.joints` builds both halves of a joint from the same sizes, so that the gap is not forgotten on one side: a pin with its socket, the collar of a lid, an insert with its pocket, a button, a hinge pin, a boss for a self-tapping screw.

```python
from build123d import Pos
from model_parts.joints import pin

# lid and box are your parts
peg = pin(4, 6, gap=0.65)         # 4 across, 6 long, a gap of 0.65 on a side
lid = lid + Pos(10, 10, 5) * peg.part
box = box - Pos(10, 10, 5) * peg.cut
```

Take a gap no smaller than `required_mm` in the answer of `agent3d check`: for two PETG parts of 40 x 30 mm it is 0.62. **The joints have not been printed yet:** begin with a test piece. The idea and some of the sizes are from [Amagine3D](https://github.com/amagine-ai/Amagine3D) (Apache 2.0).

## How far to trust the sizes

The description of a part begins with its reliability: `[measured]`, `[datasheet]`, `[seller's drawing]`, `[common module]` or `[assumed]`. `model_parts/__init__.py` says what they mean. **No part has been measured yet**, so in [agent3d](https://github.com/aadegtyarev/agent3d) declare them like this:

```python
Body(material="bought_generic", made="bought", measured=False, source="model-parts: a seller's drawing")
```

The check then allows for the unknown size.

## Adding or correcting a part

- A function without required arguments, with its axis and zero described: boards lie flat, the underside of the board at z = 0, components on top.
- In the description: reliability, source, what is assumed and what is not drawn. Do not invent an unknown size: take it with room to spare and write "assumed".
- You measured a bought part: correct the size and write `[measured]` with the date.
- Check: `uv run python -m unittest discover -s tests -t .`

The sizes were collected on 26.12.2026.

## Licence

Copyright 2026 Degtyarev Alexandr. [Apache-2.0](LICENSE): the parts may go into your models, closed ones included. Some of the joints in `joints.py` are adapted from Amagine3D, its licence is in [`licenses/`](licenses/Amagine3D-Apache-2.0.txt).
