# India Rainfall Data Analysis Dashboard

## Project Overview

The India Rainfall Data Analysis Dashboard is a Python-based data analysis and visualization project that explores daily rainfall observations across 20 Indian cities from 2016 to 2025.

The project uses Python, Pandas, Matplotlib, Plotly, and Streamlit to clean, analyse, visualize, and interact with rainfall data.

## Features

- Daily rainfall data analysis
- Year-wise rainfall trends
- Month-wise rainfall analysis
- City-wise average annual rainfall comparison
- Wettest and driest month identification
- Seasonal rainfall distribution
- Interactive city and year filters
- Interactive charts and summary metrics
- Filtered dataset download in CSV format

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Plotly
- Streamlit

## Project Structure

```text
RainfallDataAnalysis/
├── dataset/
│   └── cleaned_rainfall.csv
├── reports/
├── output/
├── analysis.py
├── visualization.py
├── dashboard.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd RainfallDataAnalysis
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run dashboard.py
```

## Dashboard

The dashboard provides interactive rainfall charts, city comparisons, seasonal analysis, and downloadable filtered records.

## Data Note

The dataset contains daily observations for 20 Indian cities. Combined city rainfall totals should not be interpreted as official India-wide area-weighted rainfall.

## Author

Aarti Makwana