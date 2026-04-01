# 🍽️ Market Entry Strategy Simulator
### Cloud Kitchen / Food Delivery · India · 15 Cities · FY 2024–25

A **Big 4-style data + AI pipeline** to simulate market attractiveness
for cloud kitchen / food delivery entry across 15 Indian cities.

Built as part of a consulting analytics framework combining demographics,
consumer demand, competitive intelligence, and cost economics into a
single **Market Attractiveness Index (MAI)**.

---

## 🚀 Live App
> Deploy on Streamlit Cloud and paste your URL here

---

## 📊 What It Does

| Feature | Description |
|---|---|
| **City Rankings** | MAI scores for 15 cities with live filtering |
| **Weight Simulator** | Adjust formula weights via sidebar sliders — rankings update instantly |
| **Score Charts** | Bar chart, radar, bubble chart, stacked breakdown |
| **Pune Case Study** | Real-data deep dive with unit economics & entry playbook |
| **Methodology** | Full data sources, assumptions, and formula documentation |

---

## 🧮 The Formula

```
MAI = (0.30 × Population Score)
    + (0.20 × Income Score)
    + (0.30 × Demand Score)
    − (0.20 × Cost Index)
    − (0.15 × Competition Score)
```

All inputs normalised to a **1–10 scale** using min-max normalisation.

---

## ⚙️ Run Locally

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/market-entry-simulator.git
cd market-entry-simulator

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

---

## 📁 Project Structure

```
market-entry-simulator/
├── app.py                  ← Main Streamlit application
├── requirements.txt        ← Python dependencies
├── .gitignore              ← Git ignore rules
└── README.md               ← This file
```

---

## 🏙️ Cities Covered

| Tier | Cities |
|---|---|
| Tier 1 | Delhi, Mumbai, Bangalore, Hyderabad, Chennai, Pune, Ahmedabad |
| Tier 2 | Jaipur, Lucknow, Indore, Chandigarh, Coimbatore, Bhubaneswar, Nagpur |
| Tier 3 | Mysuru |

---

## 📋 Data Sources

- **Demographics**: Census 2011 + MOSPI GSDP + Maharashtra Economic Survey 2023–24
- **Demand**: IMARC Group India Food Delivery Market 2024 · Mobility Foresights
- **Competitors**: Rebel Foods, EatClub, Inc42 industry filings
- **Cost Data**: Magicbricks/99acres commercial proxies · Labour Bureau
- **Pune Specific**: JLL Commercial Leasing Report 2024

---

## 🛠️ Built With

- [Streamlit](https://streamlit.io) — App framework
- [Pandas](https://pandas.pydata.org) — Data engineering
- [NumPy](https://numpy.org) — Numerical computing
- [Plotly](https://plotly.com) — Interactive charts

---

*Big 4 Analytics Framework · Strategy & Analytics Practice*
