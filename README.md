# A01_5512
This repository contains my OPIM5512 Assignment 01 work. The goal of this assignment is to practice using GitHub, GitHub Desktop, branches, pull requests, and a small Python plotting workflow.

## Data
This project uses the California Housing dataset from `scikit-learn`.

The dataset includes housing-related variables such as median income, house age, average rooms, average bedrooms, population, average occupancy, latitude, longitude, and median house value.

## Project Structure
```text
A01_5512/
├── README.md
├── requirements.txt
├── src/
│   └── boxplot.py
└── figs/
    └── boxplot.png
```

## Environment Setup
I created a conda environment specifically for this course and installed the required packages inside that environment.

Create the environment:

```bash
conda create -n OPIM5512 python=3.11 -y
```

Run the requirements file inside the environment:

```bash
conda run -n OPIM5512 python -m pip install -r requirements.txt
```

## How to Run
Run the plotting script from the main repository folder:

```bash
conda run -n OPIM5512 python src/boxplot.py
```

## Output
The script creates a 2x2 boxplot figure using selected columns from the California Housing dataset.

The output is saved here:

```text
figs/boxplot.png
```

## Assignment Notes
For this assignment, I created the repository, worked on a `dev` branch, committed and pushed my changes, opened a pull request, merged it into `main`, and deleted the `dev` branch.