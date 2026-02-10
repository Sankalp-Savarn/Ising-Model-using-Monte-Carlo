# Ising Model Monte Carlo Simulation

A small Monte Carlo simulation of the 2D Ising model: a grid of spins
(+1 / -1) that settles into ordered or disordered patterns depending
on temperature, simulated with the Metropolis algorithm.

Status: ✅ complete (v1.0).

## Project overview

This project simulates how spins behave on a grid at different
temperatures. Think of it like a checkerboard where every square holds
a tiny arrow pointing either up or down.

- At **low temperature**, nearby arrows prefer to line up with each
  other, so large ordered patches form.
- At **high temperature**, arrows flip randomly and mostly ignore
  their neighbors, so the grid looks like noise.

See [`docs/observations.md`](docs/observations.md) for the write-up of
what actually happens at each temperature.

## Project structure

```
src/ising/        core package: grid init, energy, Metropolis step
scripts/           runnable demos, one per project milestone
notebooks/          the exploratory Jupyter notebook version
tests/             small sanity checks for the physics functions
docs/               written observations / results
plots/              generated figures (git-ignored, folder kept via .gitkeep)
```

## Setup

```bash
pip install -r requirements.txt
```

## Usage

Run any of the milestone scripts from the repo root, as modules (this
keeps the `src.ising` imports working without extra path setup):

```bash
python -m scripts.step1_view_grid
python -m scripts.step2_single_temperature
python -m scripts.step3_multi_steps_T0_5
python -m scripts.step4_multi_temperature
```

Or open `notebooks/Ising_Model_Monte_Carlo.ipynb` for the full
walkthrough with explanations.

## Results summary

Near T ≈ 2 the system undergoes a phase transition: below it, spins
lock into large ordered domains; above it, the grid is essentially
random noise. Full notes in [`docs/observations.md`](docs/observations.md).

## Running tests

```bash
python -m tests.test_energy
```
