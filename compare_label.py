"""Compare labeled protein concentration (not dietary intake)."""
import argparse
import math

def protein_per_100g(serving_grams: float, protein_grams: float) -> float:
    """Return protein grams per 100 grams of powder."""
    if not all(map(math.isfinite, (serving_grams, protein_grams))):
        raise ValueError("Both values must be finite numbers.")
    if serving_grams <= 0 or not 0 <= protein_grams <= serving_grams:
        raise ValueError("Serving must be positive; protein must be between zero and serving weight.")
    return 100 * protein_grams / serving_grams

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("serving_grams", type=float)
    parser.add_argument("protein_grams", type=float)
    args = parser.parse_args()
    try:
        print(f"{protein_per_100g(args.serving_grams, args.protein_grams):.1f} g protein per 100 g powder")
    except ValueError as exc:
        parser.error(str(exc))
