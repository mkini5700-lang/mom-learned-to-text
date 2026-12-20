# Notes

- Bounty: `u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8`
  (Mom Just Learned to Text: The One-Liner), gate 1–120 UTF-8 chars in
  `/output/entry.txt`, top 5 paid.
- Entry is 68 characters, one line, no trailing newline.
- `main.py` is deterministic, standard library only, no network. Output
  directory from `OUTPUT_DIR`, else `MAKEFUN_OUTPUT_DIR`, else `/output`.
  Writes via a temp file in the same directory, chmod 0644 explicitly,
  then atomic `os.replace`.
- Selection process and full variant records: `TOURNAMENT.md`.
- Suggested entry title: Hi Honey!! -Mom
