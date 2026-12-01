# Poker Analysis Engine
[![Python Tests](https://github.com/anthonysettembro9-cloud/poker-analysis-engine/actions/workflows/tests.yml/badge.svg)](https://github.com/anthonysettembro9-cloud/poker-analysis-engine/actions/workflows/tests.yml)

A Python-based computational probability engine for Texas Hold'em, featuring Monte Carlo simulation, exact combinatorial enumeration, hand evaluation, and guaranteed-outcome optimization.

## Features

- Five-card and seven-card hand evaluation
- Complete hand ranking and tie-breaking
- Monte Carlo probability estimation
- Exact combinatorial enumeration
- Known and unknown opponent simulation
- Preflop, flop, turn, and river support
- Guaranteed-outcome detection
- Performance benchmarking
- Statistical accuracy analysis
- Automated regression tests
- Matplotlib data visualization

## Performance

Baseline Monte Carlo benchmarks on an Apple M3:

| Simulations | Execution Time |
|---:|---:|
| 100 | 0.0328s |
| 1,000 | 0.3504s |
| 10,000 | 3.4260s |

Baseline throughput: approximately 2,900 simulations per second.

### Algorithm Optimization

Guaranteed-outcome detection eliminates redundant computation by identifying mathematically certain results.

In a guaranteed-outcome scenario with four known community cards:

- Requested simulations: 1,000,000
- Required board evaluations: 44
- Execution time: 0.0182 seconds
- Reduction in evaluations: 99.9956%

These improvements apply specifically to guaranteed-outcome scenarios.

## Statistical Accuracy

Monte Carlo estimates are validated against exact combinatorial enumeration.

In one experiment using 100,000 simulations:

- Exact probability: 19.3939%
- Estimated probability: 19.5040%
- Absolute error: 0.1101 percentage points

### Probability Convergence

![Monte Carlo Convergence](visualizations/monte_carlo_convergence.png)

### Absolute Error

![Monte Carlo Error](visualizations/monte_carlo_error.png)

## Architecture

| Component | Responsibility |
|---|---|
| deck.py | Card generation and sampling |
| evaluator.py | Five-card hand classification |
| seven_card_evaluator.py | Seven-card evaluation and tie-breaking |
| simulator.py | Monte Carlo probability engine |
| exact_simulator.py | Exact enumeration and guaranteed-outcome detection |

## Repository Structure

```text
poker-analysis-engine/
├── src/
├── tests/
├── benchmarks/
├── experiments/
├── visualizations/
├── main.py
├── requirements.txt
└── README.md
```

## Installation

```bash
git clone https://github.com/anthonysettembro9-cloud/poker-analysis-engine.git
cd poker-analysis-engine
python3 -m pip install -r requirements.txt
```

## Usage

Run the interactive simulator:

```bash
python3 main.py
```

Run the automated tests:

```bash
python3 -m tests.test_simulator
```

Run the guaranteed-outcome benchmark:

```bash
python3 -m benchmarks.benchmark
```

Generate statistical accuracy graphs:

```bash
python3 -m experiments.accuracy_test
```

## Technologies

- Python
- Matplotlib
- Monte Carlo Methods
- Combinatorics
- Computational Statistics
- Algorithm Design
- Automated Testing
- Git and GitHub

## Development

Independently designed, implemented, tested, and optimized.

The original development stages are preserved in the repository's Git history and the archive/learning-lab branch.
