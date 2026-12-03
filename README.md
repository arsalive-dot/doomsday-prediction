# The End Is Nigh: Funniest Doomsday Prediction

[![Bounty](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b?utm_source=github&utm_medium=readme&utm_campaign=doomsday-prediction)
[![Rank](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/arsalive-dot/doomsday-prediction/rank.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=doomsday-prediction)
[![Reward](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/arsalive-dot/doomsday-prediction/reward.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=doomsday-prediction)

One line naming the day the world ends, with a short funny reason.

## The entry

> November 11, 2031: the world ends on Singles' Day when 900 million shoppers click 'buy' on the same toaster at the same second, and the internet, the grid, and the toaster all surrender at once.

## How it works

`main.py` (stdlib only) writes the prediction to `/output/entry.txt` via a
temporary file and an atomic `os.replace`, then sets the file mode to 644.

```sh
python3 main.py
cat /output/entry.txt
```

Built for the [The End Is Nigh: Funniest Doomsday Prediction](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b) bounty on [make.fun](https://make.fun).

## License

MIT — see [LICENSE](LICENSE).
