# 🌾 Project Samarth TN – Rainfall & Crop Productivity Dashboard
---

##  Overview

Project Samarth TN is a data analytics dashboard built using **Streamlit** to study how **rainfall impacts crop productivity** in Tamil Nadu.  
It provides interactive visualizations for rainfall trends, crop productivity trends, and rainfall–crop correlations.

---

##  Features

-  Analyze rainfall trends over the years  
-  Visualize productivity trends of key crops  
-  Study correlation between annual rainfall and crop yields  
-  Built using Python, Streamlit, Pandas, Seaborn, and Matplotlib

---

##  Dataset

Data sourced from:
- Tamil Nadu Government Open Data Portal (rainfall statistics)
- Agriculture Department Reports (crop productivity data)

Files used:
- `data/rainfall.csv`
- `data/crops.csv`

---

##  Installation

```bash
# Clone this repository
git clone https://github.com/<your-username>/project_samarth_tn.git
cd project_samarth_tn

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py