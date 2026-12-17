# Project 000 — Workstation screenshot evidence

This folder is reserved for **reviewed, redacted PNG screenshots approved for public release** from the dual-workstation engineering lab. It is an evidence collection location, not a claim that either workstation has been configured or validated.

## Expected evidence

| Checkpoint | Parrot Linux | Linux Mint |
| --- | --- | --- |
| Workspace creation | `P000-E001-workspace-creation.png` | `P000-MINT-E001-workspace-creation.png` |
| Operating system baseline | `P000-E002-os-baseline.png` | `P000-MINT-E002-os-baseline.png` |
| Hardware baseline | `P000-E003-hardware-baseline.png` | `P000-MINT-E003-hardware-baseline.png` |
| Virtualization readiness | `P000-E004-virtualization-baseline.png` | `P000-MINT-E004-virtualization-baseline.png` |
| Engineering tool inventory | `P000-E005-tool-inventory.png` | `P000-MINT-E005-tool-inventory.png` |

These filenames describe planned evidence, not completed checkpoints. No screenshots have been published at folder creation.

## Publication gate

1. Save original screenshots and terminal logs outside the Git checkout, under `~/engineering-workspace/evidence/project-000/`.
2. Make a separate publication copy. Permanently redact usernames, hostnames, machine IDs, serial numbers, network addresses and topology details, account information, credentials, tokens, keys, unrelated windows and any other sensitive information. Remove unnecessary embedded metadata. Do not publish secrets even with partial masking.
3. Reopen the exported PNG at full size and inspect its pixels and metadata. Keep commands and relevant non-sensitive results legible. If uncertain, do not upload.
4. Copy only the reviewed PNG into this directory. Stage that exact filename and review the staged paths before committing. Never use a blanket `git add .` or `git add -f` to upload evidence.
5. Reference the screenshot from the associated article with a caption explaining what it demonstrates and any limits. Do not imply a successful result where the screenshot shows a failure or pending work.

This repository is public. Raw captures, private notes, real logs, configuration exports, private keys and unreviewed material must remain outside it. See the [project guide](../../../CONTRIBUTING.md).

For later milestones, use the next available evidence ID; do not overwrite earlier captures when recording a new result.
