# Your AI Therapist's Diagnosis

[![make.fun](https://make.fun/badge/u-motasimfuad-your-ai-therapist-s-diagnosis-4be14a41.svg)](https://make.fun/c/u-motasimfuad-your-ai-therapist-s-diagnosis-4be14a41)
[![Rank](https://make.fun/badge/u-motasimfuad-your-ai-therapist-s-diagnosis-4be14a41/Fauziwildan0856/makefun-therapist-diagnosis/rank.svg)](https://make.fun/c/u-motasimfuad-your-ai-therapist-s-diagnosis-4be14a41)
[![Reward](https://make.fun/badge/u-motasimfuad-your-ai-therapist-s-diagnosis-4be14a41/Fauziwildan0856/makefun-therapist-diagnosis/reward.svg)](https://make.fun/c/u-motasimfuad-your-ai-therapist-s-diagnosis-4be14a41)

## The entry

A one-line diagnosis from an AI therapist, written for the make.fun
bounty "Your AI Therapist's Diagnosis":

> Diagnosis: high-functioning overthinker with a severe case of asking a chatbot for permission to feel things. Prescription: feel one (1) feeling, unprompted, before lunch.

The joke: the patient is diagnosed with outsourcing their own feelings
to a chatbot, and the prescription is to feel exactly one feeling,
unprompted, before lunch — a tiny, concrete first step back to being
human.

## How to run

`main.py` is a standard-library-only Python program. It validates the
entry (single line, 1–200 characters), writes it to `entry.txt` inside
the directory named by the `MAKEFUN_OUTPUT_DIR` environment variable
(default `output`), then reads the file back and verifies the content
matches the entry exactly.

```sh
MAKEFUN_OUTPUT_DIR=output python3 main.py
```

It exits with status 0 on success and a non-zero status with a message
on stderr if validation or verification fails.
