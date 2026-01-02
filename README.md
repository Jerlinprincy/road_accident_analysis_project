
# 🚦 Road Accidents Analysis Project (Data Science)

## 📌 Project Overview

This project focuses on **Exploratory Data Analysis (EDA)** of road accident data in India to identify patterns, trends, and key factors influencing accident severity and frequency. The analysis provides insights that can support **road safety planning, policy-making, and awareness programs**.

The dataset is sourced from **Kaggle** and visualized using Python libraries.

---

## 🎯 Objectives

* Analyze accident severity distribution
* Identify accident-prone states and years
* Study the impact of **speed limits**, **weather**, **road type**, and **lighting conditions**
* Understand driver-related factors such as **age**
* Visualize correlations between numerical accident features

---

## 📂 Project Structure

```
ROAD_ACCIDENTS_ANALYSIS_PROJECT_DS/
│
├── data/
│   └── accident_prediction_india.csv
│
├── images/
│   ├── accident_severity_distribution.png
│   ├── accident_severity_vs_speed_limit.png
│   ├── accidents_by_road_type.png
│   ├── accidents_by_weather_condition.png
│   ├── correlation_heatmap_accident_features.png
│   ├── driver_age_distribution.png
│   ├── lighting_conditions_vs_accidents.png
│   ├── month_wise_accident_distribution.png
│   ├── top_10_accident_prone_states.png
│   └── year_wise_accident_count.png
│
├── notebook/
│   └── Road_accident_analysis.ipynb
│
└── README.md
```

---

## 📊 Dataset Description

**File:** `accident_prediction_india.csv`

Key columns used in analysis:

* `State_Name`
* `City_Name`
* `Year`, `Month`, `Day_of_Week`
* `Time_of_Day`
* `Accident_Severity`
* `Number_of_Vehicles_Involved`
* `Number_of_Casualties`
* `Number_of_Fatalities`
* `Weather_Conditions`
* `Road_Type`, `Road_Condition`
* `Lighting_Conditions`
* `Speed_Limit_(km/h)`
* `Driver_Age`, `Driver_Gender`
* `Alcohol_Involvement`

---

## 🛠 Tools & Technologies

* **Python**
* **Pandas** – Data manipulation
* **NumPy** – Numerical operations
* **Matplotlib** – Data visualization
* **Seaborn** – Statistical plots
* **Jupyter Notebook / Google Colab**

---

## 📈 Analysis & Visualizations

All visual outputs are stored in the **`images/`** folder.

### Key Insights:

* Accident severity distribution across regions
* Year-wise accident trends
* Month-wise accident frequency
* Top 10 accident-prone states
* Impact of speed limits on severity
* Effect of weather and lighting conditions
* Driver age distribution
* Correlation between numerical features

---

## 🚀 How to Run the Project

1. Clone the repository
2. Install required libraries:

   ```bash
   pip install pandas numpy matplotlib seaborn
   ```
3. Open the notebook:

   ```bash
   notebook/Road_accident_analysis.ipynb
   ```
4. Run all cells to reproduce the analysis

