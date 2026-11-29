# Contributing
 
Thanks for helping. These resources are used by students revising on their own, so the bar is simple: everything must be correct, and everything must make sense to someone who isn't "technical".
 
You don't need to write code to contribute. Reporting a mistake is the most useful thing most people can do.
 
## Ways to help
 
| You want to... | Do this |
|---|---|
| Report a mistake in a slide, exercise or solution | [Open an issue](../../issues). Say which file, which slide or function, and what's wrong. |
| Say something was confusing | Open an issue. "I didn't understand X on slide 12" is useful feedback, not a complaint. |
| Suggest a new exercise or topic | Open an issue first, so we can agree it fits before you write it. |
| Fix or improve code, tests or explanations | Open a pull request (see below). |
| Tell us how you used this with a class | Email [partnerships@resseti.com](mailto:partnerships@resseti.com). |
 
## Reporting a mistake
 
A good issue includes:
 
- **Where:** the file name, and the slide number or function name.
- **What it says now**, and **what you think it should say**.
- **Why**, if you can: a spec reference, a worked calculation, or what happens when you run the code.
Students: if you're not sure whether it's a mistake or you've misunderstood, open the issue anyway. If you got confused, others will too.
 
## How the repo fits together
 
```
check.py                      the checker students run
programming/
  checking.py                 shared helpers for the tests (PE and KG messages, load, expect_error)
  NN-topic-name/
    README.md                 the explanation, hints and learning notes for the topic
    topic.py                  the exercise file students edit
    test_topic.py             the checks for that topic
  solutions/
    topic.py                  the worked solution, same name as the exercise file
data-representation/
  slides-pdf/                 the slide decks
tests/
  check_data_representation.py   recalculates every number in the slide decks
```
 
## Changing the programming exercises
 
### The rules
 
1. **Every failing check must say what kind of mistake it is.** Start the assertion message with `PE` (process error: the student knows the idea but slipped) or `KG` (knowledge gap: the idea itself needs another look). This is the whole point of the repo, so a bare `assert` with no message won't be merged.
2. **Messages say what to look at, not the answer.** "Check front also uses MOD" is good. Pasting the correct line of code is not.
3. **Test names set the level.** `test_1_...` is ★ Warm-up, `test_2_...` is ★★ Core, `test_3_...` is ★★★ Exam stretch.
4. **Don't rename functions or classes** in an existing exercise. Students may already have work in that file, and the checker finds it by name.
5. **Unfinished parts stay as `raise NotImplementedError`** in the exercise file, so the checker shows them as NOT STARTED rather than as errors.
6. **Every exercise needs a matching worked solution** in `programming/solutions/` that passes every check.
7. **Stick to the AQA 7517 spec.** Reference the spec section in the file's docstring, and keep code to the standard library so it runs in IDLE with nothing extra installed.
### Choosing PE or KG
 
Ask: would a student who fully understands this topic still make this mistake on a bad day?
 
- **Yes:** it's a process error. Off-by-one, forgetting to update a pointer, a missed edge case.
- **No:** it's a knowledge gap. Using a stack where a queue was needed, integer division where real division was meant, not knowing a linear queue doesn't reuse space.
Where possible, check for the knowledge gap first, then the process error. For example, in `test_queues.py` the check that items came out in reverse order (a stack, not a queue) runs before the check for the exact order.
 
### A good check
 
```python
def test_2_circular_wraps_round():
    cq = q.CircularQueue(3)
    for x in (1, 2, 3):
        cq.enqueue(x)
    assert cq.dequeue() == 1
    cq.enqueue(4)
    assert cq.rear == 0, PE + f"after filling index 2, rear should wrap to (2 + 1) MOD 3 = 0, not {cq.rear}."
```
 
It tests one idea, uses small values a student can trace by hand, and the message shows what was expected and what they got.
 
## Changing the slides
 
The slide source files aren't in this repo yet, only the PDFs. For now, report slide mistakes or suggestions as issues and we'll make the change.
 
Every number in the decks must also be added to or updated in `tests/check_data_representation.py`. If you spot a worked example or practice answer that isn't checked there, a pull request adding it is very welcome.
 
## Before you open a pull request
 
Run both checks from the main folder. They're the same ones GitHub Actions runs on every change:
 
```
python check.py --all --solutions
python tests/check_data_representation.py
```
 
Both must pass. Then:
 
- Keep each pull request to one topic or one fix.
- Say in the description what you changed and why.
- If you changed what students see (a README, an exercise or a message), read it as a student would. Short sentences, plain words, no unexplained jargon.
## Writing style
 
- UK spelling.
- Write for a student working alone at home. If a word might be new, explain it or link to the [glossary](programming#words-you-might-see).
- Describe the spec in your own words. Don't copy AQA's specification text, mark schemes or past paper questions into this repo.
## Licence
 
By contributing, you agree that your code is released under the MIT licence and your written material under CC BY-NC-SA 4.0, the same as the rest of the repo. See [LICENSE](LICENSE).
 
