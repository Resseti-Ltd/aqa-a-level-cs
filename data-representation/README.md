# Data representation (AQA 7517 section 4.5)

Six slide decks covering every statement in section 4.5. Each one has worked examples drawn as bit-by-bit diagrams, "Watch out" notes on the most common mistakes, practice slides after every skill, and exam-style questions with a mark scheme.

| Deck | Spec | PDF |
|---|---|---|
| 1. Number systems, bases and units | 4.5.1 to 4.5.3 | [PDF](slides-pdf/1%20Number%20systems%2C%20bases%20and%20units%20(4.5.1-4.5.3).pdf) |
| 2. Unsigned binary and two's complement | 4.5.4.1 to 4.5.4.3 | [PDF](slides-pdf/2%20Unsigned%20binary%20and%20twos%20complement%20(4.5.4.1-4.5.4.3).pdf) |
| 3. Fixed and floating point | 4.5.4.4 to 4.5.4.9 | [PDF](slides-pdf/3%20Fixed%20and%20floating%20point%20(4.5.4.4-4.5.4.9).pdf) |
| 4. Information coding systems | 4.5.5 | [PDF](slides-pdf/4%20Information%20coding%20systems%20(4.5.5).pdf) |
| 5. Images, analogue and digital | 4.5.6.1 to 4.5.6.6 | [PDF](slides-pdf/5%20Images%2C%20analogue%20and%20digital%20(4.5.6.1-4.5.6.6).pdf) |
| 6. Sound, compression and encryption | 4.5.6.7 to 4.5.6.10 | [PDF](slides-pdf/6%20Sound%2C%20compression%20and%20encryption%20(4.5.6.7-4.5.6.10).pdf) |

In the PDFs every practice answer is visible, so they double as revision notes.

**To get a deck:** click its PDF link. GitHub shows a preview. To save it, click the **download** button (a downward arrow, top right of the preview). If the preview is slow, that's just GitHub loading a big file: give it a few seconds.

**Which deck first?** Go in order. Deck 1 (number bases and units) is what everything else builds on, and decks 2 and 3 need you to be quick at binary conversions.

## Every answer is checked in code

Every worked example and practice answer in the decks is recalculated by [`tests/check_data_representation.py`](../tests/check_data_representation.py), and GitHub Actions runs it on every change. Found a mistake anyway? Please [open an issue](../../../issues).
