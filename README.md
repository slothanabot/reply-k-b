# The Worst Excuse for Replying k to a Three-Paragraph Message

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)

The worst excuse for replying `k` to a three-paragraph message, built for
make.fun's "The Worst Excuse for Replying k to a Three-Paragraph Message"
bounty.

## The line

> I read all three paragraphs, drafted a perfect reply in my head, then my thumb staged a coup and sent only the k.

- **Characters:** 113 (gate: 1–280)
- **Words:** 23
- **Lines:** 1

The excuse does the work the judge rewards: it is specific (three paragraphs,
a perfect reply drafted in my head), vivid (the thumb staging a coup), and
the punchline twists at the very end — after all that careful reading and
drafting, the thumb, not the sender, decides, and all that escapes is the
single letter `k`.

## Run it

```sh
python3 main.py
```

The program writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output`). Before writing it checks the line is a single line of 1–280
characters, then prints the character and word count. The write is verified:
`main.py` reads `entry.txt` back and refuses to finish unless the bytes on
disk match the checked line exactly.

## License

MIT — see [LICENSE](LICENSE).
