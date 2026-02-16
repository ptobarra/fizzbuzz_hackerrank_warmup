# FizzBuzz - HackerRank Warm-up Problem

A classic programming challenge that tests basic control flow and modulo operations.

## Problem Description

You are given a number `n`.

For every integer `i` from 1 to `n`, print:

- **FizzBuzz** if `i` is divisible by both 3 and 5
- **Fizz** if `i` is divisible by 3 only
- **Buzz** if `i` is divisible by 5 only
- Otherwise, print `i`

Print one result per line.

---

## Example

Suppose `n = 15`.

**Output:**

Here's a README.md file formatted for your GitHub repository:

1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz

---

## Explanation

- The numbers **3, 6, 9, and 12** are multiples of 3 (but not 5), so print `Fizz` on those lines.
- The numbers **5 and 10** are multiples of 5 (but not 3), so print `Buzz` on those lines.
- The number **15** is a multiple of both 3 and 5, so print `FizzBuzz` on that line.
- None of the other values is a multiple of either 3 or 5, so print the values of `i` on those lines.

---

## Constraints

0 < n < 2 × 10⁵

---

## Solution

The solution is implemented in Python and can be found in [FizzBuzz.py](FizzBuzz.py).

### Usage

Run with Python:

```bash
python FizzBuzz.py
```

Or use the provided shell script:

./fizzbuzz.sh

When prompted, enter a positive natural number to see the FizzBuzz sequence up to that number.

## About

This is a warm-up problem from HackerRank, designed to practice fundamental programming concepts including:

- Loops and iteration
- Conditional statements
- Modulo operations
- Basic I/O operations
