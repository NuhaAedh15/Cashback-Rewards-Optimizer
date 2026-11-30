# Cashback Rewards Optimizer

## Project Overview

A Python-based optimization project designed to maximize credit card cashback rewards across multiple spending categories while respecting individual card spending limits.

The project compares Brute-Force and Dynamic Programming algorithms to evaluate correctness, execution time, memory consumption, and scalability.

Originally developed in May 2025 as part of the Design and Analysis of Algorithms course at Imam Muhammad ibn Saud Islamic University (IMSIU).

## Features

- Cashback reward optimization.
- Brute-force exhaustive search.
- Dynamic programming with state tracking.
- Backtracking for optimal card assignment reconstruction.
- Spending limit validation.
- Reproducible randomized dataset generation.
- Execution time benchmarking.
- Memory usage profiling.
- Algorithm result comparison.

## Technologies Used

- Python 3
- itertools
- tracemalloc
- Random
- Time

## Algorithms

### Brute-Force

Evaluates possible card-category assignments, validates spending constraints, and selects the assignment with the highest total cashback.

### Dynamic Programming

Tracks reachable spending states and their maximum cashback values, reducing redundant calculations and reconstructing the optimal assignment through backtracking.

## Benchmark Results

Retested on macOS using Python 3.13.1 in December 2026.

| Metric | Small | Medium | Large |
|---|---:|---:|---:|
| Categories | 3 | 6 | 8 |
| Cards | 2 | 4 | 5 |
| Brute-Force Time (s) | 0.0002 | 0.0422 | 2.5919 |
| Dynamic Programming Time (s) | 0.0001 | 0.0248 | 1.5697 |
| Brute-Force Memory (KB) | 0.94 | 0.50 | 0.95 |
| Dynamic Programming Memory (KB) | 4.14 | 322.11 | 91590.97 |
| Maximum Cashback | $49.33 | $120.00 | $131.45 |
| Correctness Comparison | PASS | PASS | PASS |

## Key Findings

- Both algorithms returned matching cashback totals across all three datasets.
- Dynamic programming reduced execution time by approximately 39.4% on the large test dataset.
- Brute-force required considerably less memory.
- The experiments demonstrate the trade-off between execution speed and memory consumption.

These measurements represent a single benchmark run and may vary depending on hardware and runtime conditions.

## How to Run

No external Python libraries are required.

Run the optimization demonstration:

`python3 algorithms.py`

Run the performance benchmarks:

`python3 benchmark.py`

## Project Structure

- `algorithms.py` — Algorithm implementations, example dataset, and result visualization through terminal output.
- `benchmark.py` — Random dataset generation, performance measurement, and correctness comparison.
- `README.md` — Project documentation.

## Skills Demonstrated

- Algorithm design and analysis
- Dynamic programming
- Combinatorial optimization
- Computational complexity
- Performance benchmarking
- Memory profiling
- Python development

## Limitations and Future Improvements

- Dynamic programming can require substantial memory as the number of reachable states increases.
- Each spending category is assigned to a single card.
- The project uses illustrative credit card data.
- Future improvements include integer-based monetary calculations, stronger edge-case testing, independent memory profiling, and an interactive user interface.

## Contributors

- Nuha Aedh Alrubayyi
- Dan Riyad Alhumrani

## Academic Context

Design and Analysis of Algorithms — CS1211

Imam Muhammad ibn Saud Islamic University (IMSIU)

2025
