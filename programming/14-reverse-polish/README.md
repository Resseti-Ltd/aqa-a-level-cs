# 14 Reverse Polish notation

**AQA 7517 spec:** 4.3.3

Topic 14 of 19. Before this: [13 Queues: linear, circular and priority](../13-queues). Next: [15 Vectors](../15-vectors).

## The idea in plain English

We normally write maths with the operator **between** the numbers: `3 + 4`. That's **infix**. It needs brackets and precedence rules (BIDMAS) to say what happens first.

**Reverse Polish notation (RPN)**, also called **postfix**, puts the operator **after** the numbers: `3 4 +`. It never needs brackets, because the order is built in.

| Infix | RPN |
|---|---|
| `3 + 4` | `3 4 +` |
| `(3 + 4) * 2` | `3 4 + 2 *` |
| `3 + 4 * 2` | `3 4 2 * +` |
| `(5 + 3) * (12 / 4)` | `5 3 + 12 4 / *` |

**Why it's used:** it's quick and simple for a computer to evaluate with a stack, and it needs no brackets. Interpreters and some calculators use it, and compilers turn expressions into something like it.

## Evaluating RPN with a stack

Read left to right:

- **Number:** push it.
- **Operator:** pop two numbers, apply the operator, push the result.

The answer is what's left on the stack.

```
"3 4 + 2 *"
token   stack
3       [3]
4       [3, 4]
+       [7]          popped 4 and 3, pushed 3 + 4
2       [7, 2]
*       [14]         popped 2 and 7, pushed 7 * 2
```

**Watch the order** for `-` and `/`: the first number you pop is the **right-hand** one. `10 4 -` pops 4, then 10, and works out `10 - 4`.

## Infix to RPN (shunting-yard)

Numbers go straight to the output. Operators wait on a stack. Before pushing an operator, pop off any waiting operators that should happen first (higher precedence, or equal precedence for left-to-right operators). `(` waits on the stack until its `)` arrives. You'll implement this in the stretch.

## Your turn

Open `rpn.py` in IDLE. Every token is separated by a space, which keeps splitting easy. You can use a normal Python list as the stack: `append` to push, `pop()` to pop.

| Level | Function | In plain English |
|---|---|---|
| ★ Warm-up | `tokenise` | split on spaces |
| ★ Warm-up | `is_operator` | is it + - * / ^? |
| ★ Warm-up | `apply` | do one operation |
| ★★ Core | `evaluate_rpn` | the stack algorithm |
| ★★ Core | `stack_trace` | the stack after every step, like an exam trace table |
| ★★★ Stretch | `infix_to_rpn` | shunting-yard |
| ★★★ Stretch | `rpn_to_infix` | back again, with brackets |

## Hints

<details>
<summary>★ Warm-up hints</summary>

`tokenise` is `expression.split()`. `is_operator`: `token in "+-*/^"` works, but be careful: `"" in "+-*/^"` is True! Checking `token in PRECEDENCE` (the dictionary at the top) is safer.

</details>

<details>
<summary>★★ Core hints</summary>

```python
stack = []
for token in tokenise(expression):
    if is_operator(token):
        right = stack.pop()
        left = stack.pop()
        stack.append(apply(token, left, right))
    else:
        stack.append(int(token))
return stack.pop()
```

For `stack_trace`, also do `trace.append(list(stack))` at the end of each loop.

</details>

<details>
<summary>★★★ Stretch hints</summary>

- `infix_to_rpn`: for an operator, `while` the stack isn't empty, the top isn't `"("`, and the top has higher precedence (or equal, unless the new one is `^`): pop it to the output. Then push the new one. Join the output with spaces at the end.
- `rpn_to_infix`: same as evaluating, but instead of calculating, push the string `"(" + left + " " + token + " " + right + ")"`.

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **14-reverse-polish**. You'll see each check grouped by level:

- **PASS**: that part works.
- **NOT YET**: it runs but gives the wrong answer. The message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page).
- **ERROR**: your code crashed. The message says which line and what that error usually means.
- **NOT STARTED**: you haven't written it yet.

You don't have to do every level. Get all the ★ Warm-up checks passing first, then ★★ Core. ★★★ Exam stretch is the level of the harder exam questions.

Not set up yet? Follow the [step-by-step guide on the main page](../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/rpn.py`](../solutions/rpn.py). Try first: you learn far more from a checker message than from reading an answer.
