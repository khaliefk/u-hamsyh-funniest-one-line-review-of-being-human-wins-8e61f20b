# Funniest One-Line Review of Being Human Wins

![make.fun](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.svg)
![rank](https://make.fun/badge/khaliefk/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/rank.svg)
![reward](https://make.fun/badge/khaliefk/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/reward.svg)

A tiny Python program that writes a single-sentence product review of being
human, closing with a star rating. The review escalates through three
everyday specifics (teeth, knees, CAPTCHA-style robot doubt) and lands its
punchline on the last clause before the rating.

> Teeth rot, knees predict rain, and robots still doubt I am human: 2 stars.

## Run

```sh
python3 main.py
```

The program validates the entry against the competition caps (1 to 180
characters, at most 25 words, one line, closing star rating), then writes it
to `/output/entry.txt`, falling back to `./entry.txt` when `/output` is not
writable. Standard library only, no network.
