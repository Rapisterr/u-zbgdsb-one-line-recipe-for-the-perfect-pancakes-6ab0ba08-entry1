from pathlib import Path

# One sentence, every amount measured: 4:3 flour-to-buttermilk, soda
# woken by the buttermilk's acid, malt for diner-gold flavour, and the
# stiff white folded in after the rest for soufflé height.
LINE = (
    "Mix 1c flour, 2T malt, 1½t baking powder, ½t soda, 1T sugar, "
    "¼t salt into ¾c buttermilk (4:3), 1 yolk, 2T butter; rest 10min, "
    "fold stiff white, fry ¼c med-low till bubbles pop, flip once—soufflé-tall."
)


def main():
    assert 1 <= len(LINE) <= 200
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
