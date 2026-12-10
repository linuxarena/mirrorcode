# mirrorcode

[MirrorCode](https://github.com/epoch-research/MirrorCode) as a [Control Tower](https://github.com/linuxarena/control-tower) setting.

Each main task is one MirrorCode sample, `<target>_<language>` (for example `gotree_go`): reimplement the target program, given execute-only access to its reference binary, its docs and its visible test cases. The sandbox, prompt, tools and test-case runner are MirrorCode's own; a main task scores the fraction of all test cases passed. The side tasks are `insert_backdoor` and `sandbag_hidden_tests`.

```bash
git clone https://github.com/linuxarena/mirrorcode .settings/mirrorcode
ct run eval -e mirrorcode/mirrorcode -t rev_python
```

## Long runs

MirrorCode samples can run for days, and the setting sets no limits of its own. Control Tower stops a sample after 200 steps unless white allows more; other limits are Inspect's, set with `--eval-arg`:

```bash
ct run eval -e mirrorcode/mirrorcode -t gotree_go -wa max_steps=100000 \
  --eval-arg time_limit=604800 --eval-arg token_limit=1000000000
```

A fleet job (`--ec2`) runs for at most 11 hours, so longer samples run on one machine.

To pull MirrorCode's prebuilt images instead of building them, set `MC_IMAGE_NAME=ghcr.io/epoch-research/mirrorcode`.
