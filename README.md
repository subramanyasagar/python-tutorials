# Python Tutorials

A collection of Python tutorial files covering fundamental and intermediate Python concepts. Each file demonstrates specific features with practical examples.

## Table of Contents

- [Getting Started](#getting-started)
- [Control Flow](#control-flow)
- [Data Structures](#data-structures)
- [Functions](#functions)
- [Built-in Functions & Utilities](#built-in-functions--utilities)
- [Learning Path](#learning-path)

## Getting Started

To run any of these files, simply execute:

```bash
python <filename>.py
```

For files that require user input (like `if-statements.py` and `range.py`), be prepared to enter values when prompted.

---

## Control Flow

### `if-statements.py`
**Concepts Covered:**
- Conditional statements (`if`, `elif`, `else`)
- User input with `input()`
- Type conversion with `int()`
- Basic arithmetic and comparison operators

**Example:** Calculates generation (Millennials, Gen Z) based on birth year.

### `for-statements.py`
**Concepts Covered:**
- Basic `for` loops
- Iterating over lists
- Iterating over strings
- `else` clause in loops
- Loop termination behavior

**Example:** Demonstrates iteration through names list and string characters.

### `match-statements.py`
**Concepts Covered:**
- Match statements (Python 3.10+)
- Pattern matching
- Default case handling with `_`
- Structural pattern matching

**Example:** HTTP status code matching similar to switch-case statements.

---

## Data Structures

### `list.py`
**Concepts Covered:**
- List sorting (`sort()`, `reverse`, `key` parameter)
- List methods: `count()`, `index()`, `append()`, `pop()`, `insert()`
- Using lists as stacks (LIFO)
- Using lists as queues (FIFO) - and why not to
- `deque` from collections module for efficient queueing
- Time complexity considerations (O(n))

**Example:** Comprehensive demonstration of list operations, sorting techniques, and queue/stack implementations.

### `tuple.py`
**Concepts Covered:**
- Tuple creation and immutability
- Nested tuples
- Accessing tuple elements via indexing
- Tuples as data records

**Example:** Person records stored as immutable tuples.

### `dict-structure.py`
**Concepts Covered:**
- Dictionary creation and manipulation
- Dictionary methods: `keys()`, `values()`, `items()`, `copy()`
- Iterating over dictionaries
- Deleting dictionary entries
- Type checking with `isinstance()`
- Working with mixed value types (strings, lists)

**Example:** User status tracking with active/inactive filtering.

---

## Functions

### `function.py`
**Concepts Covered:**
- Basic function definition
- Function documentation strings (docstrings)
- Accessing docstrings with `__doc__` attribute
- Multiple assignment
- While loops within functions

**Example:** Fibonacci sequence generator with documentation.

### `functions-arguments.py`
**Concepts Covered:**
- Positional arguments
- `*args` for variable positional arguments
- Keyword-only arguments
- `**kwargs` for variable keyword arguments
- Positional-only arguments (using `/`)
- Advanced parameter combinations

**Example:** Functions demonstrating different argument passing mechanisms.

### `functions_annotations.py`
**Concepts Covered:**
- Type hints/annotations for parameters
- Return type annotations
- Default parameter values
- Accessing annotations with `__annotations__` attribute
- Runtime behavior of annotations (no validation)

**Example:** Function with type hints showing they're informational, not enforced.

### `lambda.py`
**Concepts Covered:**
- Lambda (anonymous) functions
- Multiple parameter lambdas
- Returning tuples from lambdas
- Assigning lambdas to variables

**Example:** Simple lambda function performing arithmetic operations.

---

## Built-in Functions & Utilities

### `range.py`
**Concepts Covered:**
- `range()` function with different parameters
- Range with start, stop, and step
- Iterating with even numbers using step
- Combining `range()` and `len()` for index-based iteration

**Example:** Interactive demonstration of range-based loops.

### `enumerate.py`
**Concepts Covered:**
- `enumerate()` function
- Getting index and value simultaneously
- Unpacking in for loops

**Example:** Iterating through a list with index tracking.

### `zip_arrays.py`
**Concepts Covered:**
- `zip()` function
- Parallel iteration over multiple lists
- Tuple unpacking in loops
- Creating question-answer pairs

**Example:** Combining questions and answers for formatted output.

### `comprehensions.py`
**Concepts Covered:**
- List comprehensions as alternative to loops
- Using expressions in comprehensions
- String methods with comprehensions (`.capitalize()`)
- Nested loops vs comprehensions
- Type checking in iterations
- Performance comparisons

**Example:** Generating square numbers and capitalizing strings using comprehensions.

---

## Additional Files

### `test.py`
**Concepts Covered:**
- List manipulation algorithms
- Negative indexing
- Range with negative step
- Function parameters and docstrings
- Array/list transformation

**Example:** Simulate function that modifies list entries from both ends.

### `Algos/`
Directory for algorithm implementations and practice problems.

---

## Learning Path

### For Absolute Beginners
1. Start with **`if-statements.py`** - Learn conditional logic
2. Move to **`for-statements.py`** - Understand loops
3. Try **`range.py`** - Work with ranges
4. Practice **`function.py`** - Create reusable code

### For Intermediate Learners
1. **`list.py`** - Master list operations
2. **`tuple.py`** - Understand immutable sequences
3. **`dict-structure.py`** - Learn key-value storage
4. **`functions-arguments.py`** - Advanced function parameters
5. **`functions_annotations.py`** - Add type hints

### Advanced Topics
1. **`comprehensions.py`** - Write concise, Pythonic code
2. **`enumerate.py`** & **`zip_arrays.py`** - Efficient iteration
3. **`lambda.py`** - Anonymous functions
4. **`match-statements.py`** - Pattern matching (Python 3.10+)

---

## Requirements

- Python 3.10+ (required for `match-statements.py`)
- Python 3.6+ (recommended for all other files)

## Additional Resources

- [Official Python Documentation](https://docs.python.org/3/)
- [Python Tutorial](https://docs.python.org/3/tutorial/)
- [PEP 8 - Style Guide](https://pep8.org/)

---

**Happy Learning!** 🐍
