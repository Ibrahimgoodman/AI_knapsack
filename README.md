# Knapsack optimization project

This project compares a Genetic Algorithm (GA) and a Memetic Algorithm (MA) on two versions of the knapsack problem.

The primary project experiments use 10-item instances. A separate synthetic 20-item experiment is included as supplemental reference; its results are not combined with the primary 10-item results. No 30-item experiment is included.

- **0-1 knapsack:** each item can be selected once or not selected.
- **Unbounded knapsack:** any whole-number quantity of each item can be selected, while staying within the backpack capacity.

The exact dynamic-programming solver is used to check the answers from GA and MA. The experiment uses the same instances and paired random seeds for both algorithms.

## Project files

- `genetic.py` contains the Genetic Algorithm.
- `memetic.py` contains the Memetic Algorithm and its hill-climbing search.
- `knapsack.py` contains the solution checks, repair function, and exact solver.
- `data_loader.py` reads the original and experimental CSV files.
- `experiments.py` runs the main GA and MA comparisons.
- `data set/` contains the two original five-item CSV files.
- `data/ga_ma_experiment_instances.csv` contains the 10-item experiment instances used by `experiments.py`.
- `data/fully_generated_20_items.csv` contains 10 fully synthetic 20-item instances for a separate supplemental reference experiment.
- `results/` stores experiment output CSV files and charts.

## Install the requirements

Use Python 3, then install the packages listed in `requirements.txt`:

```powershell
python -m pip install -r requirements.txt
```

The project uses pandas to read and write CSV data, Matplotlib for charts, and Jupyter to open the notebooks.

## Run the main experiment

From the project folder, run:

```powershell
python experiments.py
```

The main script reads `data/ga_ma_experiment_instances.csv`. It runs 20 repetitions for each instance and both knapsack variants, then writes:

- `results/experiment_runs.csv` — the individual GA and MA results.
- `results/experiment_summary.csv` — averages and other summary measures.

The default settings are a population of 30, 50 generations, mutation rate 0.08, and local-search budget 15. The GA and MA settings are defined in `experiments.py`, `genetic.py`, and `memetic.py`.

## Open the notebooks

From the project folder, start Jupyter with:

```powershell
jupyter notebook
```

- `visualization.ipynb` makes charts from the main experiment results.
- `analysis.ipynb` studies algorithm settings using the primary 10-item results and a selected 10-item instance. Running all cells includes additional experiments and can take several minutes.
- `analysis_fully_generated_20_items.ipynb` recreates the supplemental synthetic 20-item data set, runs both algorithms on both variants, and displays its separate reference results and charts. Its experiment run takes several minutes.
- `random_test_cases.ipynb` runs the algorithms on random test cases and compares their answers with the exact solver.

The supplemental 20-item data set is synthetic project data, not a public benchmark. Keep its results separate from the primary 10-item experiment.
