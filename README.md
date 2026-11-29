# AQA A-level Computer Science: free resources by Resseti

Free, checked resources for **AQA A-level Computer Science (7517)**, made by [Resseti](https://resseti.com).

Most revision material only tells you whether you got something right. These resources also tell you **why it went wrong**:

- a **process error** means you know the method but slipped when you used it (fix: check your working)
- a **knowledge gap** means the idea itself needs another look (fix: reread the topic)

**You don't need to be "techy" to use any of this.** If you've never used GitHub before, that's fine: everything below is step by step.

## What's here

| Folder | What you get | What you need |
|---|---|---|
| [`data-representation`](data-representation) | Six slide decks covering all of section 4.5: binary, two's complement, floating point, character codes, images, sound, compression and encryption. Worked examples, practice questions and answers. | Nothing. Just open the PDFs. |
| [`programming`](programming) | Exercises on stacks, queues and graphs. You write the code, then a checker tells you what's right and what kind of mistake you made. Worked solutions included. | Python (free, about 5 minutes to install). |

## I just want the slides

1. Click [`data-representation`](data-representation), then [`slides-pdf`](data-representation/slides-pdf).
2. Click the deck you want. GitHub shows a preview.
3. To save it, click the **download** button (a downward arrow, top right of the preview).

## I want to try the programming exercises

You only need to do steps 1 and 2 once.

### Step 1: install Python

1. Go to [python.org/downloads](https://www.python.org/downloads/) and click the big yellow **Download** button. The site picks the right version for your computer.
2. Open the file you downloaded and follow the steps. If it asks anything you're unsure about, the default answer is fine.
3. Python comes with a simple program for writing and running code called **IDLE**. That's all you need. Find it in your Start menu (Windows) or Applications folder (Mac): search for "IDLE".

Already use something else, like VS Code or Thonny? That works too.

On a school computer where you can't install things? See [Can't install Python?](#cant-install-python) below.

### Step 2: download this repository

A "repository" (or "repo") is just a folder of files stored on GitHub.

1. At the top of this page, click the green **Code** button.
2. Click **Download ZIP**.
3. Find the ZIP in your Downloads folder and unzip it:
   - **Windows:** right-click it, choose **Extract All**, then **Extract**.
   - **Mac:** double-click it.
4. You now have a normal folder called `aqa-a-level-cs-main`. Use that folder, not the ZIP. (Opening files straight from inside the ZIP is the most common reason things don't work.)

### Step 3: do an exercise

Start with **stacks**: it's the gentlest one.

1. Open the folder `programming`, then `4.2-data-structures`, then `stacks`.
2. Read the explanation on the [stacks page](programming/4.2-data-structures/stacks) (it's the same as the `README.md` file in that folder).
3. Open IDLE, choose **File > Open**, and open `stack.py` from that folder.
4. Find the first line that says `raise NotImplementedError`. Replace it with your own code. Save with **Ctrl+S** (or **Cmd+S** on a Mac).

Never written a method inside a class before? The [programming guide](programming#your-first-method-step-by-step) walks through the first one with you.

### Step 4: check your work

1. In IDLE, choose **File > Open** and open `check.py`. It's in the main `aqa-a-level-cs-main` folder, not inside `programming`.
2. Press **F5** (or choose **Run > Run Module** from the menu).
3. Type the number of the exercise (for example `1` for stacks) and press **Enter**.

You'll see a line for each check:

```
  [ PASS ]  new stack is empty

  [ NOT YET ]  full exactly at size
      Process error: with 3 of 3 places used the stack is full. Check your is_full condition: top == size - 1.

  [ NOT STARTED ]  peek does not remove
      You haven't written this part yet (it still says raise NotImplementedError).
```

- **PASS**: that part works.
- **NOT YET**: your code runs but gives the wrong answer. The message says whether it looks like a process error or a knowledge gap, and what to look at.
- **ERROR**: your code crashed. The message says which line, and what that kind of error usually means.
- **NOT STARTED**: you haven't written that part yet. That's normal when you begin.

Fix something, save, and press F5 in `check.py` again. Repeat until everything passes. Nobody gets them all first time: that's the point.

## Stuck?

- **Each topic page has hints** that get gradually more specific. Open one hint at a time.
- **Worked solutions** are in [`programming/solutions`](programming/solutions). Try first: you learn far more from a checker message than from reading an answer.
- **Words you don't know?** See the [glossary](programming#words-you-might-see).

### Common problems

| What happens | What to do |
|---|---|
| I can't find IDLE | Search your computer for "IDLE". If it isn't there, Python didn't finish installing: run the installer again. |
| Pressing F5 does nothing | Click inside the `check.py` window first, then press F5. On some laptops you need **Fn + F5**. |
| The checker says no tests ran, or can't find exercises | Make sure you unzipped the folder (Step 2) and opened `check.py` from inside it. |
| The checker doesn't notice my changes | Save the exercise file first (Ctrl+S or Cmd+S), then run `check.py` again. |
| `SyntaxError` or "Python can't read your code yet" | Look at the line it names. It's usually a missing colon `:` at the end of a line, a missing bracket, or spaces at the start of the line that don't line up. |

### Can't install Python?

If your school computer won't let you install anything, you can run everything in your web browser with **GitHub Codespaces** (you need a free GitHub account):

1. At the top of this page, click **Code**, then the **Codespaces** tab, then **Create codespace on main**.
2. Wait a minute while it opens. It looks like a code editor in your browser.
3. Open exercise files from the list on the left, edit and save as normal.
4. To check your work, click in the panel at the bottom (the "terminal"), type `python check.py` and press Enter.

Free accounts get plenty of hours each month for this.

## Accuracy

Every worked solution is tested, and every numerical answer in the slide decks is recalculated in code. This all re-runs automatically whenever anything changes. If you still spot a mistake, please [open an issue](../../issues) (click **New issue** and describe what's wrong). That's the fastest way to get it fixed for everyone.

## Notes

- Not affiliated with or endorsed by AQA. Spec references are to the AQA A-level Computer Science (7517) specification. Spec content is described in our own words, and no past paper questions are reproduced.
- These are practice resources. They are not NEA project material.

## Licence

Code is under the [MIT licence](LICENSE). Slides and written material are under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/): free to use and adapt with credit, not for resale. See [LICENSE](LICENSE).
