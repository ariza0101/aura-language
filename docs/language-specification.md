# Aura language specification — 0.1 foundation

This document records the behaviour implemented by the current interpreter. It is a versioned description of the existing language, not a promise that future versions will preserve every detail. The executable implementation and conformance tests are authoritative when a discrepancy is found; update this document and tests together.

## Execution model

- Runtime: Python 3.10+.
- Pipeline: source text → lexer tokens → recursive-descent/precedence-climbing parser → internal syntax tree → tree-walking interpreter.
- An `Interpreter` instance owns a global environment. Reusing the instance preserves global variables between calls to `run`.
- The public `run(source, output=print)` helper creates a new interpreter for each call.
- This implementation is experimental and is not a sandbox. Do not execute untrusted source.

## Lexical rules

- Identifiers begin with a Unicode alphabetic character or underscore; later characters may be alphanumeric or underscore.
- Keywords: `let fn return if else while for in break continue true false nil and or not import as try catch throw finally elif match case`.
- Integers, decimal floating-point literals, and scientific notation (for example, `1.25e3`, `2E-2`) are supported. Exponents require at least one digit after the optional sign.
- Single- and double-quoted strings are supported.
- String escapes: `\\n`, `\\r`, `\\t`, `\\\\`, `\\"`, and `\\'`. Unknown escapes currently insert the escaped character without the backslash.
- `#` begins a comment through the end of the line.
- Newlines and semicolons separate statements. Newlines are also accepted around entries in array and map literals.
- Blocks use braces.

## Grammar (EBNF)

The grammar below describes the supported surface syntax. Newline handling is context-sensitive in the current parser; this grammar is intentionally a readable summary, not a parser-generator input.

```ebnf
program       = { separator }, { statement, { separator } } ;
separator     = newline | ";" ;
statement     = let-stmt | fn-stmt | return-stmt | if-stmt
              | while-stmt | for-stmt | import-stmt | try-stmt | throw-stmt | "break" | "continue"
              | assignment | expression ;
let-stmt      = "let", identifier, "=", expression ;
fn-stmt       = "fn", identifier, "(", [ parameters ], ")", block ;
parameters    = identifier, { ",", identifier } ;
return-stmt   = "return", [ expression ] ;
if-stmt       = "if", expression, block, { "elif", expression, block }, [ "else", block ] ;
match-stmt    = "match", expression, "{", { "case", expression, block }, "}" ;
while-stmt    = "while", expression, block ;
for-stmt      = "for", identifier, "in", expression, block ;
import-stmt   = "import", string, "as", identifier ;
try-stmt      = "try", block, [ "catch", identifier, block ], [ "finally", block ] ;
throw-stmt    = "throw", expression ;
block         = "{", { separator }, { statement, { separator } }, "}" ;
assignment    = identifier, "=", expression
              | indexed-target, "=", expression ;
indexed-target = primary, { call | index }, index ;
expression    = unary, { binary-operator, unary } ;
unary         = ( "-", "!" | "not" ), unary | postfix ;
postfix       = primary, { call | index | slice | member } ;
member        = ".", identifier ;
call          = "(", [ expression, { ",", expression } ], ")" ;
index         = "[", expression, "]" ;
slice         = "[", [ expression ], ":", [ expression ], [ ":", [ expression ] ], "]" ;
primary       = number | string | "true" | "false" | "nil"
              | identifier | array | map | "(", expression, ")" ;
array         = "[", [ expression, { ",", expression }, [ "," ] ], "]" ;
map           = "{", [ expression, ":", expression,
                { ",", expression, ":", expression }, [ "," ] ], "}" ;
```

## Operator precedence

From highest to lowest:

1. Calls, indexing, and member access.
2. Unary `-`, `!`, `not`.
3. `*`, `/`, `%`.
4. `+`, `-`.
5. `<`, `<=`, `>`, `>=`.
6. `==`, `!=`.
7. `and`.
8. `or`.

Binary operators are parsed left-associatively. Assignment is a statement, not an expression.

## Values and semantics

| Aura type | Current runtime representation | Notes |
|---|---|---|
| number | Python `int` or `float` | No separate integer-width or overflow contract |
| string | Python `str` | Indexing returns a one-character string |
| boolean | Python `bool` | Literals are `true` and `false` |
| nil | Python `None` | A function without a return produces nil |
| array | Python `list` | Mutable, zero-based, may contain mixed values |
| map | Python `dict` | Mutable; keys must be hashable |

Truthiness is false for `nil`, `false`, numeric zero, and the empty string. Other values, including empty arrays and empty maps, are currently truthy.

`and` and `or` short-circuit and currently return booleans. Equality and ordering follow the underlying Python value operations where supported; this is an implementation detail that needs a future language-level definition before a stable 1.0 release.

## Variables, scopes, and functions

- `let name = value` defines or replaces a name in the current environment.
- `name = value` updates the nearest existing binding. Assigning an undefined name is an error.
- Conditional and loop bodies execute in child environments.
- Each `for` iteration receives a child environment containing that iteration's loop variable; the loop variable does not leak into the parent scope. Arrays yield values, maps yield keys in insertion order, and strings yield one-character strings. The iterable is snapshotted when the loop starts, so mutations to the original array or map do not change the active iteration.
- Functions use lexical closures: a function retains the environment in which it was declared.
- Parameters are local to a call. Duplicate parameter names are rejected.
- Argument expressions are evaluated before invocation. User-defined functions require an exact argument count.
- `return` exits the current function; a missing return value is nil.
- `break` and `continue` apply to the nearest active loop in the same function. They cannot escape across a function boundary.

## Collections

- Arrays use zero-based indexes. Negative indexes follow Python list/string indexing in this version.
- Maps use key/value pairs and support indexed reads and writes; `delete(map, key)` removes a key and reports whether it existed.
- Nested indexed assignment is supported for arrays and maps.
- Strings support indexed reads and slicing but not indexed assignment.
- Arrays and strings support Python-style slicing: [start:end], omitted bounds, and optional [start:end:step]. The end is exclusive; negative bounds and steps are supported; a zero step is an error. Slicing returns a new array or string.
- Invalid reads and writes are converted to Aura runtime errors.
- Map keys must be hashable under the current Python-backed implementation.
- Array and map literals accept trailing commas and multiline entries.

## Modules

The current experimental interpreter supports file-based module imports:

```aura
import "math.aura" as math
print(math.square(9))
print(math.pi_approx)
```

- Module paths must be quoted, end in `.aura`, and be relative to the file containing the import.
- Absolute paths are rejected. Relative paths may use `..`; imports are not a filesystem sandbox.
- A module runs in its own environment with the standard built-ins available.
- All top-level user-defined names are exposed through the imported module namespace. Built-ins are not exported.
- Module functions retain their module environment through lexical closures.
- Modules are cached by their resolved file path for the lifetime of an `Interpreter` instance.
- Circular imports are detected and reported.
- Importing from an in-memory `run(source)` call is rejected because there is no source-file location. Use `Interpreter.run_file(path)` or the CLI.
- Importing executes the module's source code. Only import trusted files; Aura is not a sandbox.

## Pattern selection

A match statement evaluates its subject once and checks case expressions from top to bottom. The wildcard name `_` matches any remaining value and must be the final case. Matching uses Aura equality; this is expression matching, not structural destructuring.

## Condition chains

Use `elif` for additional conditions after an `if` block. `else if` is also accepted as an equivalent spelling.

## Functional collection operations

- `map(array, callback)` invokes the callback once per item and returns a new array of results.
- `filter(array, callback)` invokes the callback once per item and returns a new array containing items whose callback result is truthy.
- `reduce(array, initial, callback)` folds from left to right, passing the accumulator and current item to the callback.
- All three operations require an array as their first argument. Aura function callbacks use lexical closures and must accept the documented number of arguments.
- These operations do not mutate their input. Empty `map` and `filter` calls return empty arrays; empty `reduce` returns its initial value.

## Exceptions

Aura supports explicit thrown values and catching runtime errors:

```aura
fn load_score() {
    throw "score file is unavailable"
}

try {
    print(load_score())
} catch problem {
    print("Could not load score: " + problem)
}
```

- `throw expression` raises the evaluated Aura value. The catch variable receives that original value.
- Runtime `AuraError` failures are also caught; the catch variable receives the error message as a string.
- The catch variable is local to the catch block.
- A try statement requires a catch or finally block. The optional finally block always runs, including when control exits through a throw, runtime error, return, break, or continue. An error raised by finally overrides a pending exit.
- There is no typed exception hierarchy yet.
- Lexer and parser errors occur before execution and cannot be caught by Aura code.
- Function returns and loop-control signals (`break` and `continue`) pass through try/catch unchanged.

## Built-ins

| Built-in | Current behaviour |
|---|---|
| `print(...values)` | Prints space-separated Aura-formatted values |
| `assert(condition[, message])` | Returns nil when the condition is truthy; otherwise raises an Aura error using the optional message |
| `input(prompt)` | Reads a line from the host input function |
| `len(value)` | Length of strings, arrays, or maps |
| `type(value)` | Returns a simple Aura type label |
| `str(value)` | Aura-formatted string conversion |
| `int(value)`, `float(value)` | Host numeric conversions |
| `range(stop)`, `range(start, stop[, step])` | Returns an array of integers |
| `abs(value)`, `min(...)`, `max(...)`, `sqrt(value)` | Numeric helpers |
| `floor(value)`, `ceil(value)` | Round a number down or up to the nearest integer |
| `round(value[, digits])` | Round a number to the nearest integer or requested decimal places |
| `append(array, value)` | Mutates an array and returns it |
| `pop(array[, index])` | Removes and returns an array item; default index is -1 |
| `keys(map)`, `values(map)` | Return arrays of map keys or values |
| `delete(map, key)` | Remove a map entry and return true, or false when absent; reject non-map targets and unhashable keys |
| `has(collection, item_or_key)` | Checks membership in an array, map, or string |
| `sum(array)` | Adds numeric array items; rejects booleans and non-numeric values |
| `all(array)`, `any(array)` | Test whether every or at least one item is truthy; empty arrays return true and false respectively |
| `map(array, callback)`, `filter(array, callback)`, `reduce(array, initial, callback)` | Transform, select, or fold arrays using Aura or supported host callbacks; inputs are not mutated |
| `upper(value)`, `lower(value)`, `trim(value)` | Uppercase, lowercase, or trim a string |
| `split(value[, separator])`, `join(separator, array)` | Split a string into an array or join an array of strings |
| `replace(value, old, new)` | Replace all occurrences of a substring |
| `starts_with(value, prefix)`, `ends_with(value, suffix)`, `contains(value, part)` | String prefix, suffix, and substring checks |
| `enumerate(array_or_string[, start])` | Returns `[index, value]` pairs, beginning at the optional integer start (default 0) |
| `zip(array_or_string, ...)` | Returns arrays of corresponding items and stops at the shortest input; zero inputs return an empty array |
| `sorted(array)`, `reversed(array_or_string)` | Return a new sorted or reversed array without mutating the input |

## Errors and limits

- Lexer and parser errors include line and column for many syntax errors.
- All failures use `AuraError`, which preserves the human-readable message and exposes `code`, `phase`, `source`, `line`, and `column` fields through `to_dict()`. The initial stable phase codes are `AURA1000` (lexical), `AURA2000` (syntax), and `AURA3000` (runtime). Lexer and parser locations are populated when available; runtime source spans and call traces are not implemented yet.
- `while` and `for` loops have a one-million-iteration guard. This is an accidental-infinite-loop guard, not a time, memory, or security sandbox.
- Host-language implementation details still leak through some conversions, comparisons, and built-ins.

## Not implemented yet

Classes, typed exceptions, remote package registries and package signing, static types, generics, traits, macros, bytecode, native compilation, async/concurrency, FFI, a stable ABI, a sandbox, a standard library beyond the listed built-ins, a language server, and engine/editor integrations are not implemented.

## Conformance rule

Every language change must update:
1. The implementation.
2. Positive, negative, boundary, and regression tests.
3. This specification and the beginner reference where relevant.
4. A runnable `.aura` example for user-facing features.
5. The agent skill and machine-readable manifest when capabilities change.

Do not promote an item to stable until semantics are specified, cross-version tests pass, compatibility is considered, and the release gates in [the master roadmap](../ROADMAP.md) are satisfied.


### Map key shorthand

Within a map literal, an identifier key resolves to the value of a bound variable with that name. If no such variable is bound, the identifier's spelling is used as a string key. Quoted string keys and other expression keys retain their normal expression semantics.
