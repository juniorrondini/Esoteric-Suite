# Chef Recipe Calc

A playful recipe calculator inspired by Chef, the esoteric language where programs read like cooking instructions.

## What it does

- Scales ingredient quantities by serving count.
- Converts common kitchen units.
- Keeps the source recipe in `recipe-calc.chef` for maximum pantry-grade absurdity.

## Run

```bash
python chef-recipe-calc/run.py
python chef-recipe-calc/run.py scale --servings 6
python chef-recipe-calc/run.py convert 3 cup tbsp
```

## Notes

The `.chef` file is the themed source artifact. The Python wrapper provides a portable runner so the example works without a Chef interpreter installed.

