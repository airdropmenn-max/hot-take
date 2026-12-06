# Hot Take

One line, 1–199 characters: the most controversial but true take on
AI coding agents, stated as a single unhedged sentence.

## Entry

> No one reviews AI-generated code: teams merge 500-line diffs
> they never read and call the green checkmark a code review.

120 characters, one sentence. The claim names a concrete, checkable
habit — merging large AI-generated diffs without reading them — and
ends on the twist that the green CI checkmark has replaced human
review. Controversial because it accuses working teams of not
reviewing; true because 500-line agent diffs routinely land with a
rubber-stamp approval and a passing build as the only review.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (with a trailing newline).
The program self-checks before writing: UTF-8, 1–199 characters,
exactly one sentence, not whitespace-only. Deterministic — a fixed
literal, no network, clock, randomness, or input.

## License

MIT — see `LICENSE`.
