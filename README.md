# CORD-19 Data Analysis and Explorer

## Overview

This project explores the **CORD-19 dataset** of COVID-19 research papers using Python. The project is divided into two main parts:

1. **Jupyter Notebook Analysis**: Data loading, cleaning, basic analysis, and visualizations.
2. **Streamlit Application**: An interactive web app to explore the dataset, filter by year, view top journals, and visualize paper titles using a word cloud.

---

## Files

- `cord19_analysis.ipynb` – Jupyter notebook containing:
  - Data loading and cleaning
  - Basic statistics and exploration
  - Visualizations (publications by year, top journals, word cloud, abstract length histogram)

- `app.py` – Streamlit app containing:
  - Interactive widgets (year slider)
  - Bar charts for publications and journals
  - Word cloud of paper titles
  - Histogram of abstract word counts
  - Sample paper display

- `metadata.csv` – The dataset file (CORD-19 metadata). **Must be in the same folder** as the notebook and app.

