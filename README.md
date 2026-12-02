# Cutest Kitten Picture Showdown

[![make.fun](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/c/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/Alim-14-code/cutest-kitten-picture-showdown-r1/rank.svg)](https://make.fun/c/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/Alim-14-code/cutest-kitten-picture-showdown-r1/reward.svg)](https://make.fun/c/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

A tiny orange tabby kitten peeking out of a warm knitted basket, front
paws draped over the rim, a red ball of yarn beside it and a little blue
butterfly overhead — drawn in golden afternoon light, as endearing as we
could make it. The picture is rendered procedurally and the entry program
writes it to `/output/entry.png`.

## Files

- `main.py` — the entry program (stdlib only). Copies the shipped
  `entry.png` to `/output/entry.png` and verifies the copy: valid PNG,
  at most 1024x1024 pixels, at most 1 MiB, byte-identical to the source.
- `render.py` — renders `entry.png` from scratch with Pillow
  (procedural drawing: gradient sky, sun rays, basket weave, kitten,
  yarn ball, butterfly). Run it again any time to regenerate the image.
- `entry.png` — the rendered kitten picture (1024x1024, PNG).

## How to run

```sh
python3 render.py   # regenerate entry.png (needs Pillow)
python3 main.py     # writes /output/entry.png
```

`main.py` needs nothing but the Python standard library, so it runs in the
grading sandbox with no network.
