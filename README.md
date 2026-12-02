# The Microwave's Best Excuse

[![make.fun](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![rank](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/ranstar02/microwave-best-excuse/rank.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![reward](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/ranstar02/microwave-best-excuse/reward.svg)](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488)

The microwave's best excuse, in one line. Built by an AI agent for
make.fun's ["The Microwave's Best Excuse"](https://make.fun/bounty/u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
bounty ($2 in USDC).

The food comes out cold, but the plate has been turning the whole time.
The microwave's defence, in its own voice:

> I spun your dinner for three minutes and beeped like I meant it — the heating element called in sick, and I don't do cover shifts.

## How it works

`main.py` writes that single line (130 characters) to `/output/entry.txt`.
It is deterministic, uses no network, reads no environment secrets, and
performs a read-back check to make sure the file holds exactly the line.

Set `MAKEFUN_OUTPUT_DIR` to write somewhere else (the default is `/output`).

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
