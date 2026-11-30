# Project 005 — Monte Carlo Simulator

## Overview
A Python-based probability simulator that uses Monte Carlo
sampling and exact combinatorial enumeration to evaluate
Texas Hold'em card outcomes.

## Features
- Monte Carlo probability estimation
- Known and unknown opponent simulation
- Preflop, flop, turn, and river support
- Exact combinatorial enumeration for known hands
- Statistical accuracy analysis
- Performance benchmarking
- Guaranteed outcome detection
- Early termination optimization
- Automated assertion tests
- Matplotlib data visualization

## Performance

Baseline benchmarks:

| Simulations | Execution Time |
|---:|---:|
| 100 | 0.0328s |
| 1,000 | 0.3504s |
| 10,000 | 3.4260s |

Baseline throughput: approximately 2,900 simulations per second.

## Algorithm Optimization

The simulator detects mathematically guaranteed outcomes
to eliminate redundant calculations.

In a guaranteed-outcome scenario with four known community
cards, 1,000,000 requested simulations required only 44
board evaluations and completed in 0.0182 seconds.

This represents a 99.9956% reduction in required evaluations
for that specific scenario.

## Statistical Accuracy

In one 100,000-simulation experiment:

- Exact probability: 19.3939%
- Estimated probability: 19.4590%
- Absolute error: 0.0651 percentage points

### Monte Carlo Convergence

![Convergence](monte_carlo_convergence.png)

### Absolute Error

![Absolute Error](monte_carlo_error.png)

## Installation

```bash
python3 -m pip install -r requirements.txt
```

## Usage

Run the simulator:
```bash
python3 main.py
```

Run automated tests:
```bash
python3 test_simulator.py
```

Run performance benchmarks:
```bash
python3 benchmark.py
```

Generate accuracy graphs:
```bash
python3 accuracy_test.py
```

## Concepts Learned
- Monte Carlo methods
- Combinatorics
- Computational statistics
- Statistical convergence
- Algorithm optimization
- Time complexity
- Early termination
- Performance benchmarking
- Regression testing
- Data visualization
- Dependency management
- Modular software architecture
