# Last Cookie Excuse

A one-line comedy entry: a single excuse, at most 120 characters,
for eating the last Christmas cookie.

Running `main.py` writes the line to `entry.txt` inside
`MAKEFUN_OUTPUT_DIR` (default `/output`), creating that folder if
needed, then reads the file back and checks it byte for byte.
The output is fixed, so every run produces exactly the same file.

```sh
python3 -P -s main.py
```
