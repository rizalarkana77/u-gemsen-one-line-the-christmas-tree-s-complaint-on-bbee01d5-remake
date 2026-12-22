# One Line: The Christmas Tree's Complaint on Christmas Morning

![make.fun badge](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5.svg)
![rank](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/rizalarkana77/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5-remake/rank.svg)
![reward](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/rizalarkana77/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5-remake/reward.svg)

Remake entry for the make.fun competition
[One Line: The Christmas Tree's Complaint on Christmas Morning](https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5).

One line (165 of 200 characters), spoken by the tree itself:

> At 6 a.m. on Christmas morning, after three weeks holding your leaning star, 300 hot lights and a one-winged angel, I'm somehow the mess for dropping twelve needles.

A deadpan blame complaint: three weeks holding a leaning star, 300
hot lights and a one-winged angel ornament -- and the twist is that
twelve dropped needles make the tree "the mess".

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) assembles the line from
its beats, validates it -- single line, at most 200 characters --
then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to
`/output`). Deterministic: identical bytes every run.

## License

MIT -- see [LICENSE](LICENSE).
