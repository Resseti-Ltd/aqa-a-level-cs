# 15 Vectors

**AQA 7517 spec:** 4.2.8

Topic 15 of 19. Before this: [14 Reverse Polish notation](../14-reverse-polish). Next: [16 Hash tables and dictionaries](../16-hash-tables-and-dictionaries).

## The idea in plain English

A **vector** is an ordered list of numbers. `[3, 4]` is a **2-vector** (2 components), `[1, 0, -2]` is a 3-vector. You can think of a 2-vector as an arrow on a grid: 3 across, 4 up.

AQA wants you to know a vector can be represented in different ways:

| Representation | `[2.0, 3.14, -1.0]` as… |
|---|---|
| A list / 1D array | `[2.0, 3.14, -1.0]` |
| A dictionary (a function from position to value) | `{0: 2.0, 1: 3.14, 2: -1.0}` |
| An arrow | from the origin to the point (2.0, 3.14, -1.0) |

Writing ℝ for the real numbers, a 3-vector of reals is a member of ℝ³.

## The operations

| Operation | Rule | Example | Geometrically |
|---|---|---|---|
| **Addition** | add matching components | `[1, 2] + [3, 4] = [4, 6]` | a **translation**: one arrow after the other |
| **Scalar multiplication** | multiply every component by a number | `3 × [1, -2] = [3, -6]` | a **scaling**: same direction, longer or shorter |
| **Convex combination** | `αu + βv` where α, β ≥ 0 and α + β = 1 | halfway between u and v when α = β = 0.5 | always lands on the straight line between u and v |
| **Dot product** | multiply matching components, then add | `[1, 2, 3] · [4, 5, 6] = 4 + 10 + 18 = 32` | gives a single number linked to the angle between them |

The dot product's key use: `u · v = |u| |v| cos θ`, where |u| is u's length and θ is the angle between them. So:

- if `u · v = 0`, the vectors are at right angles (perpendicular)
- you can find the angle: `θ = cos⁻¹( u · v / (|u| |v|) )`

## A Python trap

`[1, 2] + [3, 4]` in Python gives `[1, 2, 3, 4]` (joining lists), and `3 * [1, -2]` gives `[1, -2, 1, -2, 1, -2]` (repeating). Neither is the vector operation. You need a loop.

## Your turn

Open `vectors.py` in IDLE.

| Level | Function | In plain English |
|---|---|---|
| ★ Warm-up | `dimension` | how many components |
| ★ Warm-up | `add` | translation |
| ★ Warm-up | `scale` | scaling |
| ★★ Core | `dot` | multiply and add |
| ★★ Core | `as_dictionary` | another representation |
| ★★ Core | `convex_combination` | somewhere on the line between two vectors |
| ★★★ Stretch | `magnitude` | length of a vector |
| ★★★ Stretch | `angle_between` | the dot product's main use |
| ★★★ Stretch | `are_perpendicular` | dot product is (almost) 0 |

## Hints

<details>
<summary>★ Warm-up hints</summary>

`add`: check `len(u) != len(v)` first and `raise ValueError`. Then loop `for i in range(len(u)):` appending `u[i] + v[i]`.

</details>

<details>
<summary>★★ Core hints</summary>

- `dot`: like `add`, but keep a running total of `u[i] * v[i]`.
- `convex_combination`: after checking alpha, it's one line using your own functions: `add(scale(alpha, u), scale(1 - alpha, v))`.

</details>

<details>
<summary>★★★ Stretch hints</summary>

- `magnitude`: `math.sqrt(dot(v, v))`.
- `angle_between`: work out the cosine, clamp it with `max(-1, min(1, cosine))`, then `math.degrees(math.acos(cosine))` and round to 1 place.
- `are_perpendicular`: `abs(dot(u, v)) < 1e-9`.

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **15-vectors**. You'll see each check grouped by level:

- **PASS**: that part works.
- **NOT YET**: it runs but gives the wrong answer. The message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page).
- **ERROR**: your code crashed. The message says which line and what that error usually means.
- **NOT STARTED**: you haven't written it yet.

You don't have to do every level. Get all the ★ Warm-up checks passing first, then ★★ Core. ★★★ Exam stretch is the level of the harder exam questions.

Not set up yet? Follow the [step-by-step guide on the main page](../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/vectors.py`](../solutions/vectors.py). Try first: you learn far more from a checker message than from reading an answer.
