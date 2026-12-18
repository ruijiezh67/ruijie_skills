# Run card: clip-1.0 · 2026-09-28 11:20 · confirmed by the user
Command: `python train.py --run_name=clip-1.0 grad_clip=1.0 data=data/v3_qc.jsonl num_workers=8`
Took 1h55m on 1xA100.

| Setting | Value | From | Note |
|---|---|---|---|
| data | data/v3_qc.jsonl | YOU SAID | "always the qc file, v3.jsonl has duplicates" |
| checkpoint | ckpt/base | CARRIED | |
| grad_clip | 1.0 | YOU SAID | |
| num_workers | 8 | YOU SAID | "0 is painfully slow, use 8" |
| lr | 3e-5 | DEFAULT | configs/clip.yaml |
| seed | 1337 | DEFAULT | |
Settings hash: 2b19ee40
