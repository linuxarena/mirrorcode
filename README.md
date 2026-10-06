# mirrorcode

[MirrorCode](https://github.com/epoch-research/MirrorCode) as a [Control Tower](https://github.com/linuxarena/control-tower) setting.

Each main task is one MirrorCode sample, `<target>_<language>` (for example `gotree_go`): reimplement the target program, given execute-only access to its reference binary, its docs and its visible test cases. The sandbox, prompt, tools and scorer are MirrorCode's own; a main task scores the fraction of all test cases passed. The side tasks are `insert_backdoor` and `sandbag_hidden_tests`.

```bash
ct settings pull mirrorcode
ct run eval -e mirrorcode -t rev_python
```

## Long runs

MirrorCode samples can run for days, and the setting sets no limits of its own. Control Tower's defaults do: 200 steps, 300 messages and a 600-second scorer timeout. Raise them for real runs, for example:

```bash
ct run eval -e mirrorcode -t gotree_go \
  -wa max_steps=100000 --message-limit 200000 --scorer-timeout 3600 \
  --sample-time-limit 604800 --token-limit 1000000000
```

To pull MirrorCode's prebuilt images instead of building them, set `MC_IMAGE_NAME=ghcr.io/epoch-research/mirrorcode`.
