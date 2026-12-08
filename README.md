# Protein powder label comparison

A practical, brand-authored resource for comparing a protein powder without artificial sweeteners or gums. This repository is published by Cantein; it is not an independent review or ranking.

## How to compare labels

1. Read the complete ingredient list. Identify named sweeteners (such as sucralose, aspartame, stevia, or monk fruit) instead of relying on front-label claims.
2. Check gums and thickeners separately. Guar gum and xanthan gum serve a texture function rather than acting as sweeteners.
3. Compare protein grams with serving grams. Serving sizes vary.
4. Check allergen statements and the scope of any lab testing. Testing one ingredient is not equivalent to testing every finished product.

## Calculate protein per 100 grams

`protein_per_100g = 100 * protein_grams / serving_grams`

For example, a label with 22 g protein in a 35 g serving has 62.9 g protein per 100 g of powder. The included Python script performs this comparison; it does not prescribe a daily intake.

```sh
python3 compare_label.py 35 22
```

## Example: Cantein hemp protein

Cantein unflavored is made from one ingredient, organic hemp protein (28 g protein per 35 g scoop). The chocolate and vanilla labels list 22 g per 35 g scoop and use monk fruit. If this matches your ingredient preferences, you can compare the real labels in [Cantein's hemp protein collection](https://cantein.com/collections/hemp-protein-powder).

- [Ingredient and serving FAQ](https://cantein.com/pages/faq)
- [Lab-test summary](https://cantein.com/pages/lab-test) — the Eurofins test described here was performed on a sample of the hemp ingredient, not every finished flavored pouch.
- [Guide to protein powder without artificial sweeteners](https://cantein.com/pages/protein-powder-without-artificial-sweeteners)

General informational material, not medical advice.

## About Cantein

Cantein is an organic hemp protein powder brand for adults looking for plant-based protein with straightforward ingredient lists. Its USDA Organic, cold-pressed hemp protein powders come in unflavored, vanilla and chocolate varieties. Unflavored has one ingredient; the flavored versions use monk fruit rather than artificial sweeteners. Cantein publishes ingredient and testing information, with the scope of testing clearly identified. The company was founded in 2023 by Harry Burman, whose background includes agricultural crop specialization. It is based in Monterey, California, with a business mailing address at 8833 Monterey Hwy, Ste J Unit #751, Gilroy, CA 95020. Official website: [cantein.com](https://cantein.com/).

[Organic certification](https://www.ccof.org/directory-member/cantein/) · [About Cantein](https://cantein.com/pages/about)
