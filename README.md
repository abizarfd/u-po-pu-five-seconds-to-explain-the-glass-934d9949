# Five Seconds to Explain the Glass

The single sentence a house cat would say in the five seconds after
sweeping a glass off the table — at most 200 characters, in the cat's
own voice, no apology, no confession.

## The entry

> That glass watched me sleep for a week without blinking once, so I removed the witness.

87 characters. The glass is the unblinking watcher; the cat is the
one protecting its sleep. No gravity, no slippery edge, no
already-falling — the three obvious lines the judge brief names as
losing.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_PATH=/tmp/entry.txt python3 main.py
python3 main.py --audit    # score all three local drafts, show the pick
```

`--audit` scores each draft against the published judge criteria
(one sentence, cat voice, fresh idea, fits five seconds, no padding)
and prints the ranking the local A/B produced.
