# Learn Aura: beginner to advanced

Welcome to Aura Academy. The lessons use the language that exists in this repository today, not planned syntax. You can complete the first lessons with the current interpreter.

## Start here

Install Python 3.10 or newer, then from the repository root:

```bash
python -m pip install -e ".[dev]"
python -m aura doctor
python -m aura examples/academy/01-hello.aura
```

If you installed Aura as a package, use `aura` instead of `python -m aura`.

## Learning path

| Stage | Learn | Run |
|---|---|---|
| 1. First program | print, comments, statements | `01-hello.aura` |
| 2. Values | variables, numbers, strings, booleans | `02-values.aura` |
| 3. Decisions | comparisons and if/else | `03-decisions.aura` |
| 4. Repetition | while, for-in, break, continue | `04-loops.aura` |
| 5. Reusable code | functions, parameters, return | `05-functions.aura` |
| 6. Collections | arrays, maps, indexing, built-ins | `06-collections.aura` |
| 7. Mini project | combine functions, loops, and collections | `07-mini-project.aura` |

Run each lesson:

```bash
python -m aura examples/academy/02-values.aura
```

## Lesson 1 — your first program

Open `examples/academy/01-hello.aura`.

- `print(...)` displays values.
- A comment starts with `#`.
- New lines separate statements.

Try changing the message and running it again.

**Challenge:** print your own welcome message on two separate lines.

## Lesson 2 — values and variables

Open `02-values.aura`.

- Use `let name = "Ari"` to create a variable.
- Use `=` to update an existing variable.
- Strings use quotes; numbers do not.
- Aura supports booleans `true` and `false`, and `nil`.

**Challenge:** create `price` and `quantity`, calculate a total, and print it.

## Lesson 3 — decisions

Open `03-decisions.aura`.

An `if` statement runs its block when its condition is true. `else` handles the other case. Conditions can use `== != < <= > >=`.

**Challenge:** make a score checker with three outcomes: high, medium, and low. Use nested if/else blocks.

## Lesson 4 — loops

Open `04-loops.aura`.

- `while condition { ... }` repeats while the condition is true.
- `for item in range(1, 5) { ... }` visits values from 1 through 4.
- `break` exits a loop; `continue` skips to the next iteration.

**Challenge:** print only odd numbers from 1 to 15.

## Lesson 5 — functions

Open `05-functions.aura`.

Define a function with `fn name(parameters) { ... }`. Use `return` to send a result back.

**Challenge:** write a function that converts a minutes value into seconds.

## Lesson 6 — arrays and maps

Open `06-collections.aura`.

- Arrays: `["sword", "shield"]`, with zero-based indexes.
- Maps: `{"name": "Ari"}`, accessed by key.
- `append(array, value)`, `pop(array)`, `keys(map)`, `values(map)`, and `has(collection, key)`.

**Challenge:** create a small inventory, add an item, update a player's score, and print the final state.

## Lesson 7 — mini project

Open `07-mini-project.aura`. It combines a list, a map, a function, and a loop to calculate a simple game score summary.

**Challenge:** add another player and report who has the highest score.

## Debugging routine

When a program fails:

1. Read the full Aura error and its line/column location.
2. Check quotes, brackets, braces, commas, and statement separators.
3. Check that a variable exists before assigning to it.
4. Check indexes and map keys.
5. Reduce the program to the smallest example that still fails.
6. Run it again after each fix.

Useful commands:

```bash
python -m aura --help
python -m aura doctor
python -m pytest -q
```

## Next steps

After the beginner path, study the full [language reference](language.md), inspect [real examples](../examples/), read [AI coding-agent instructions](agent-installer.md), and explore the [apps and integrations directory](apps-plugins-connectors.md).

## What you cannot learn yet

The current runtime does not implement classes, imports/modules, a bytecode VM, a native compiler, a game engine, Blender control, video editing, or AI model training. Those are future engineering projects, not hidden syntax. The apps directory labels external tools and planned adapters honestly.
