from pathlib import Path

ENTRY = 'Fridge-Raid Protein Scramble\nIngredients: 3 eggs, 100g Greek yogurt, 1 slice bread, 80g frozen peas, 30g grated cheese, pinch of salt and chili flakes.\n1. Whisk eggs with yogurt, salt, and chili flakes.\n2. Fry peas in a dry nonstick pan for 2 minutes.\n3. Pour in eggs, stir slowly for 3 minutes until just set.\n4. Toast the bread, pile the scramble on top, finish with cheese.\nProtein: about 32g per serving. Total time: 8 minutes, one pan.'


def main() -> None:
    """Write the entry text to the output file."""
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
