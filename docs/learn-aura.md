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
| 8. Quest tracker | model game quests and rewards with maps | `08-quest-tracker.aura` |
| 9. Study quiz | compare answers using arrays and functions | `09-study-quiz.aura` |
| 10. Media timeline | total clip durations from project metadata | `10-media-timeline.aura` |
| 11. Project planner | track tasks and completion | `11-project-planner.aura` |
| 12. Leaderboard | calculate and display scores | `12-leaderboard.aura` |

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

## Lessons 8–12 — practical mini projects

These projects use only the current Aura language. They model data and logic; they do not directly control Roblox Studio, edit a video, create artwork, or connect to external apps.

- **Quest tracker:** arrays of maps, conditions, and reward totals.
- **Study quiz:** a separate list of attempted answers, a reusable comparison function, and a score.
- **Media timeline:** clip metadata and duration totals. It is not a video editor.
- **Project planner:** task status and completion counts.
- **Leaderboard:** functions, maps, and score calculations.

Run every lesson automatically:

```bash
for lesson in examples/academy/*.aura; do
  python -m aura "$lesson"
done
```

## Learn Aura for real projects

### Aura language track
Study the [formal language specification](language-specification.md), then inspect the lexer, parser, interpreter, tests, and examples. For every feature, learn its syntax, runtime behaviour, edge cases, and current limitations. Do not assume syntax from Python, JavaScript, or another language works in Aura.

### Roblox development track
Roblox games use **Luau in Roblox Studio**; Aura is not a Roblox scripting language. Start with [the Roblox starter project](../examples/roblox/README.md), learn server/client script placement, RemoteEvent validation, data persistence, profiling, and Rojo. The `aura-roblox` AI skill provides a workflow and tool references. The starter files are Luau examples and are not executed by the Aura interpreter.

### Game-engine track
Learn the engine you actually target: GDScript for Godot, C# for Unity, C++/Blueprints for Unreal, Rust for Bevy, or Luau for Roblox. Aura can model game data and logic with its current interpreter, but it is not yet an engine or native engine scripting runtime.

### Blender and 3D track
Use Blender's documented `bpy` API inside Blender's Python environment. Aura currently has no built-in Blender bridge. Learn modelling, transforms, materials, collections, rigs, animation, Geometry Nodes, rendering, and export pipelines in Blender itself.

### Video, audio, and design track
Use the appropriate external app for the deliverable: CapCut/Premiere/DaVinci for editing, After Effects/Fusion for motion graphics and compositing, FFmpeg for reproducible media processing, OBS for recording/streaming, and Canva/Photoshop/Figma/Krita for design. Aura can currently represent project metadata and planning logic, not edit or render the media itself.

### Study and documentation track
The `study-learning` skill guides explanations, guided practice, quizzes, flashcards, and revision material. The `software-quality` skill covers testing and release work. The `web-app-development` skill covers application architecture. Use original examples and verify claims against trustworthy sources.

For AI-agent setup and all specialist skills, see [the AI agent setup guide](ai-agent-setup.md).

## Reusable modules

After learning functions and collections, split reusable code into `.aura` files. Read the [module section in the language reference](language.md#modules), then run `python -m aura examples/modules/main.aura`. The example imports a math module using `import "math.aura" as math`, accesses module members with dot notation, and calls functions that retain their module scope. Imports execute source files; only import code you trust.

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

The current runtime does not implement classes, imports/modules, a bytecode VM, a native compiler, a game engine, Blender control, video editing, or AI model training. Those are future engineering projects, not hidden syntax. Roblox scripts use Luau, not Aura. The apps directory and AI skills help you work with external tools but do not claim that Aura controls them.
