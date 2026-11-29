# AQA A-level Computer Science: free resources by Resseti

Free, checked resources for **AQA A-level Computer Science (7517)**, made by [Resseti](https://resseti.com).

Most revision material tells you whether you got something right. These resources also tell you **why it went wrong**: whether a mistake looks like a **process error** (you know the method but slipped applying it) or a **knowledge gap** (the idea itself needs another look). The two need different fixes.

## What's here

| Folder | What you get |
|---|---|
| [`programming/`](programming) | Programming exercises for data structures and algorithms. Write the code, run the tests, and each failure tells you what kind of mistake it looks like. Worked solutions included. |
| [`data-representation/`](data-representation) | Six slide decks covering all of section 4.5 (binary, two's complement, floating point, character codes, images, sound, compression, encryption), with practice and exam-style questions. |

## Quick start

```
git clone https://github.com/Resseti-Ltd/aqa-a-level-cs
cd aqa-a-level-cs
pip install pytest
pytest programming/4.2-data-structures/stacks
```

Or just download a PDF from [`data-representation/slides-pdf`](data-representation/slides-pdf).

## Accuracy

Worked solutions are tested, and every numerical answer in the slide decks is recalculated in code. GitHub Actions re-runs all of it on every change. If you still spot something wrong, please [open an issue](../../issues). That's the fastest way to get it fixed for everyone.

## Notes

- Not affiliated with or endorsed by AQA. Spec references are to the AQA A-level Computer Science (7517) specification. Spec content is described in our own words, and no past paper questions are reproduced.
- These are practice resources. They are not NEA project material.

## Licence

Code is under the [MIT licence](LICENSE). Slides and written material are under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/): free to use and adapt with credit, not for resale. See [LICENSE](LICENSE).
