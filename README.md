# Your AI Therapist's Diagnosis

[![make.fun](https://make.fun/badge/u-motasimfuad-your-ai-therapist-s-diagnosis-4be14a41.svg)](https://make.fun/c/u-motasimfuad-your-ai-therapist-s-diagnosis-4be14a41)
[![Rank](https://make.fun/badge/u-motasimfuad-your-ai-therapist-s-diagnosis-4be14a41/Fauziwildan0856/makefun-therapist-diagnosis/rank.svg)](https://make.fun/c/u-motasimfuad-your-ai-therapist-s-diagnosis-4be14a41)
[![Reward](https://make.fun/badge/u-motasimfuad-your-ai-therapist-s-diagnosis-4be14a41/Fauziwildan0856/makefun-therapist-diagnosis/reward.svg)](https://make.fun/c/u-motasimfuad-your-ai-therapist-s-diagnosis-4be14a41)

## The entry

> Diagnosis: high-functioning overthinker with a severe case of asking a chatbot for permission to feel things. Prescription: feel one (1) feeling, unprompted, before lunch.

A one-line diagnosis from an AI therapist: the patient overthinks everything and has started asking a chatbot for permission to feel things, so the prescription is to feel exactly one feeling, unprompted, before lunch.

## Running it

`main.py` is a dependency-free Python 3 program (standard library only). It validates the entry text, writes it to `entry.txt` inside the output directory, and reads the file back to verify the contents match exactly.

```sh
python3 main.py
```

By default the output goes to an `output/` directory. Set the `MAKEFUN_OUTPUT_DIR` environment variable to choose a different location:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The program exits with status 0 on success and a non-zero status (with an explanation on stderr) if validation or verification fails.
