# Alarm Clock Text-Off

[![make.fun competition](https://img.shields.io/badge/make.fun-competition-blue)](https://make.fun/competitions/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![prize pool](https://img.shields.io/badge/prize-%242-gold)](https://make.fun/competitions/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![license MIT](https://img.shields.io/badge/license-MIT-green)](https://make.fun/competitions/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)

Entry for **The 5 A.M. Alarm Clock Text-Off** on make.fun: the funniest
one-line text an alarm clock could send its owner at 5 A.M.

## Approach

The line gives the clock the voice of a cheerful, faintly smug appliance
delivering a formal announcement about the owner's blanket, instead of
reaching for familiar snooze-button material. It is a single short text,
ends with a period, and lands on the first read.

## Run

```sh
python3 -P -s main.py
```

This writes the line to `/output/entry.txt`, or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set. The output is
UTF-8 text well inside the competition's 1-140 character gate.

## License

MIT. See [LICENSE](LICENSE).
