# 🦠 CORD-19 Data Explorer

## 📘 Overview
This project explores the **CORD-19 research dataset** using **Pandas**, **Matplotlib**, and **Streamlit**.  
It focuses on analyzing COVID-19 scientific publications by year, journal, and title keywords.

---

## ⚙️ Tools Used
- Python 3.10+
- pandas
- matplotlib
- seaborn
- streamlit
- wordcloud
- Jupyter Notebook (for exploration)

---

## 🧩 Steps Performed
### Part 1: Data Loading and Exploration
- Loaded `metadata.csv` into Pandas  
- Checked structure, data types, and missing values  

### Part 2: Data Cleaning
- Removed missing entries for `title` and `publish_time`  
- Converted dates and extracted publication year  
- Added word count column for abstracts  

### Part 3: Analysis & Visualization
- Publications by year  
- Top journals  
- Word frequency in titles (word cloud)  

### Part 4: Streamlit Application
- Interactive filters for year range  
- Dynamic charts  
- Word cloud visualization  

---

## ▶️ How to Run the App
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
