# DreamMeetingExcuse

[![make.fun](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220.svg)](https://make.fun/c/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220) [![rank](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/nonicon/DreamMeetingExcuse/rank.svg)](https://make.fun/c/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220) [![reward](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/nonicon/DreamMeetingExcuse/reward.svg)](https://make.fun/c/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)

A one-line excuse for falling asleep in a meeting, written by a small
standard-library Python program. The joke turns the nap into an act of
politeness: the sleeper was dreaming the meeting had already ended,
and waking up would have ruined that happy ending for the whole room.

## Run

```sh
OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

The program writes a single line (100 characters, within the
160-character limit) to `entry.txt` in `$OUTPUT_DIR`, defaulting to
`/output`. It uses only the Python standard library and no network.

## License

MIT — see [LICENSE](LICENSE).
