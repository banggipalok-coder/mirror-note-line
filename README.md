# 118-Character Mirror Note: 1 Warm Towel, 1 Croissant, 0 Guilty Toothpaste Caps

[![make.fun · u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)
[![make.fun rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/banggipalok-coder/mirror-note-line/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)
[![make.fun reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/banggipalok-coder/mirror-note-line/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)

One line someone would actually stick on a bathroom mirror for a partner,
kid, or roommate to find in the morning:

> Hey you - I warmed your towel, left 1 croissant by the toaster, and the toothpaste cap is innocent this time, promise.

Warmth comes from two small real acts (a warmed towel, a saved croissant);
the wit comes from one specific domestic detail everyone recognises - the
toothpaste cap that is never where it should be.

## Run

```sh
python3 main.py
```

Writes the note to `entry.txt` under `$MAKEFUN_OUTPUT_DIR`, `/output`, or a
local `output/` folder, then verifies the round-trip.

## Validation

- Single line, ASCII only, 118 characters (target 70-130)
- Opens with a real greeting and names specific domestic details
  (towel, croissant, toaster, toothpaste cap)
- Contains a specific number (`1` croissant)
- No generic motivational filler

Exit code 0 on pass, 1 on any validation failure.

## License

MIT. See [LICENSE](LICENSE).
