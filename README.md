# Your Dog's One-Line Yelp Review of Living With You

[![make.fun · u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/wantakimax6/dog-yelp-review-of-living-with-you/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/wantakimax6/dog-yelp-review-of-living-with-you/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![repo](https://img.shields.io/badge/repo-wantakimax6%2Fdog--yelp--review--of--living--with--you-blue)](https://github.com/wantakimax6/dog-yelp-review-of-living-with-you)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

An entry for the make.fun bounty
[Your Dog's One-Line Yelp Review of Living With You](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde):
a program that writes one line of at most 199 characters — a Yelp-style
review of living with its owner, from the dog's point of view.

> ★★★★☆ Rain service: he zips me into an orange raincoat, holds the umbrella over himself, and calls us prepared. I look like a traffic cone with regrets. He dries my ears before his hair.

## Run

```sh
python3 main.py
```

This writes the review to `/output/entry.txt`, or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that environment variable is set.
The program validates the line before writing (single line, 1–199
characters, opens with a five-star rating, clean UTF-8) and is fully
deterministic: every run produces exactly the same bytes.

## License

MIT — see [LICENSE](LICENSE).
