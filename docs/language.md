# Aura language reference (0.1 foundation)

For the detailed lexical, grammar, runtime, and compatibility specification, see [the Aura 0.1 language specification](language-specification.md).

## Comments and statements

A comment begins with `#` and continues to the end of the line. Statements are separated by newlines or semicolons. Blocks use braces. Semicolons are supported as statement separators.

## Values

The current interpreter supports integer and floating-point numbers, strings, booleans (`true`, `false`), `nil`, arrays, and maps.

## Variables

```aura
let score = 10
score = score + 5
print(score)
```

`let` creates a variable. Assignment changes an existing variable; assigning an unknown name is an error.

## Expressions

Arithmetic operators: `+`, `-`, `*`, `/`, `%`. Comparisons: `==`, `!=`, `<`, `<=`, `>`, `>=`. Boolean operators: `and`, `or`, and `!`.

Operator precedence, from low to high: `or`, `and`, equality, comparison, addition/subtraction, multiplication/division/remainder, unary operators, and function calls.

## Arrays and maps

Arrays use square brackets and zero-based indexes. Arrays can contain mixed values and nested arrays. Array and map literals may span multiple lines; separate entries with commas.

```aura
let inventory = ["potion", "key", "map"]
print(inventory[0])
append(inventory, "torch")
print(pop(inventory))
print(len(inventory))
```

Maps use braces with `key: value` pairs. Keys must be hashable values, such as strings and numbers.

```aura
let player = {"name": "Ari", "score": 120}
print(player["name"])
print(player["score"])
print(keys(player))
print(values(player))
print(has(player, "score"))
```

Indexing also works on strings. Invalid indexes produce Aura runtime errors. Arrays and maps support indexed assignment, including nested array updates. Arrays and maps are mutable values. Arrays and strings also support slicing with [start:end] and optional [start:end:step]; see the slicing section below.

## Conditions and loops

```aura
if score >= 10 {
    print("pass")
} else {
    print("try again")
}

let i = 0
while i < 3 {
    print(i)
    i = i + 1
}
```

## Iteration and loop control

Use `for name in iterable` to visit each item in a string or iterable value such as the list returned by `range`.

```aura
for number in range(1, 5) {
    if number == 2 {
        continue
    }
    if number == 4 {
        break
    }
    print(number)
}
```

- `break` exits the nearest active loop.
- `continue` skips to the next iteration of the nearest active loop.
- Using `break` or `continue` outside a loop is an error.
- The existing one-million-iteration guard applies to both loop forms; it is an accidental-infinite-loop guard, not a sandbox.

## Functional collection operations

Aura provides higher-order operations for arrays. Each callback is an Aura function (or a supported host built-in) and executes in its captured lexical environment.

```aura
fn double(value) { return value * 2 }
fn is_even(value) { return value % 2 == 0 }
fn add(total, value) { return total + value }

let numbers = [1, 2, 3, 4]
print(map(numbers, double))       # [2, 4, 6, 8]
print(filter(numbers, is_even))   # [2, 4]
print(reduce(numbers, 0, add))    # 10
```

- `map(array, callback)` returns a new array containing each callback result.
- `filter(array, callback)` returns a new array containing items whose callback result is truthy.
- `reduce(array, initial, callback)` folds left, calling the callback with the accumulated value and the next item.
- These operations do not mutate the input array. Empty arrays produce an empty result for `map` and `filter`, and return the initial value for `reduce`.

## Functions

```aura
fn add(a, b) {
    return a + b
}
print(add(2, 3))
```

Functions capture the environment in which they are declared. Parameters are local to each call. A function without `return` produces `nil`.

## Modules

Split reusable code into `.aura` files and import it with an alias. Imports are resolved relative to the importing file.

```aura
# math.aura
let pi_approx = 3.14159
fn square(value) { return value * value }

# main.aura
import "math.aura" as math
print(math.square(9))
print(math.pi_approx)
```

Run the main file with `python -m aura path/to/main.aura`. Modules have isolated top-level environments; their top-level variables and functions are available as members of the imported alias. Module functions keep access to their module's variables. Built-ins are not exported. Each module is loaded once per interpreter instance, and circular imports produce an error.

Imports require a file-backed program, so `Interpreter.run_file(path)` or the CLI must be used. Absolute module paths are rejected, but relative paths can include parent-directory segments. Importing executes code; Aura is not a sandbox, so only import files you trust.

See the [module example](../examples/modules/main.aura) and the [formal module semantics](language-specification.md#modules).

## Built-ins

`assert(condition[, message])` checks a condition using Aura truthiness and raises an Aura error when it is false.

- `print(...values)` — print values separated by spaces
- `input(prompt)` — read a line
- `len(value)` — length of a string or list
- `type(value)` — a simple type name
- `str(value)`, `int(value)`, `float(value)` — conversions
- `range(stop)` or `range(start, stop[, step])` — create a list of integers
- `abs(value)`, `min(...)`, `max(...)`, `sqrt(value)`
- `append(array, value)`, `pop(array)` — add or remove an array item
- `keys(map)`, `values(map)`, `has(collection, key_or_value)` — inspect maps or check membership
- `delete(map, key)` — remove a map entry and return whether the key existed
- `upper(string)`, `lower(string)`, `trim(string)` — change string casing or remove surrounding whitespace
- `split(string[, separator])`, `join(separator, array)` — split or combine strings
- `replace(string, old, new)` — replace all matching substrings
- `starts_with(string, prefix)`, `ends_with(string, suffix)`, `contains(string, part)` — test string content

## Limits

This release is a tree-walking interpreter. It now has basic file-based modules, but no package manager, classes, bytecode VM, native compiler, static type checker, language server, sandbox, or production-grade runtime. The loop iteration guard is a basic protection against accidental infinite loops, not a security boundary.



## Slicing arrays and strings

Use [start:end] to select a range. The start is included and the end is excluded. Either bound may be omitted, and an optional second colon adds a step.

```aura
let clips = ["intro", "gameplay", "outro"]
print(clips[1:3])  # ["gameplay", "outro"]
print(clips[:2])   # first two items
print(clips[1:])   # everything after the first item
print(clips[::-1]) # reversed copy

let title = "AuraLanguage"
print(title[4:])   # Language
```

Slices create a new array or string; they do not modify the original. Bounds and steps must be integers when supplied. A zero step is invalid. Negative bounds and steps follow Python-style slicing rules.


Map literals support identifier-key shorthand: `{name: "Aura"}` uses the string `"name"` when no variable named `name` is bound. If a variable with that name exists, its value is used as the key.

## Exceptions

Use `throw` to raise a value and `try/catch/finally` to handle explicit thrown values or runtime Aura errors. A `finally` block runs whether the try body succeeds, fails, returns, or breaks from a loop.

```aura
try {
    throw "save failed"
} catch problem {
    print("Could not save: " + problem)
}
```

The catch variable exists only inside the catch block. Runtime error messages are strings; explicitly thrown values keep their Aura type. Parser errors cannot be caught because parsing happens before execution.

## Multiple conditions

Use `elif` when checking more than two cases. Aura also accepts `else if`.

```aura
if score < 40 {
    print("Keep practising")
} elif score < 60 {
    print("Getting there")
} else {
    print("Good progress")
}
```

## Match and case

Use `match` to compare one value against ordered case expressions. Use `case _` as a final fallback.

```aura
match command {
    case "start" { print("Starting") }
    case "pause" { print("Paused") }
    case _ { print("Unknown command") }
}
```

The match value is evaluated once. Cases are checked in order and only the first match runs. This version compares expressions; it does not yet destructure arrays or maps.
