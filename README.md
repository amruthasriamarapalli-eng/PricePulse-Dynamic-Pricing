# 💰 PricePulse – Adaptive Dynamic Pricing & Revenue Optimization Engine

## 📌 Project Overview

PricePulse is an AI-powered dynamic pricing and revenue optimization project developed as part of the **Glowlogics AI Internship**.

The main goal of this project is to analyze historical product demand, product prices, and competitor pricing information to generate suitable pricing recommendations and understand their potential impact on revenue.

PricePulse provides an interactive dashboard where users can explore product-wise pricing information, compare competitor prices, and simulate different pricing strategies.

## 🎯 Project Objectives

- Analyze historical product demand and pricing patterns.
- Understand product-wise price variations.
- Compare current product prices with competitor prices.
- Generate data-driven pricing recommendations.
- Analyze the relationship between product prices and demand.
- Simulate revenue changes under different pricing strategies.
- Provide interactive visualizations through a Streamlit dashboard.

## 📊 Dataset Description

The project uses a product-level historical dataset containing:

| Dataset Information | Details |
|---|---|
| Total Records | 676 |
| Unique Products | 52 |
| Date Range | January 2017 – August 2018 |
| Target Variable | Quantity (`qty`) |
| Main Price Feature | `unit_price` |
| Competitor Features | `comp_1`, `comp_2`, `comp_3` |

Other features include product categories, total price, freight price, customer information, and historical pricing-related attributes.

## ⚙️ Project Workflow

1. **Data Collection:** Load the historical product dataset.
2. **Data Preprocessing:** Check missing values, duplicates, and data consistency.
3. **Exploratory Data Analysis:** Analyze product demand, pricing trends, and competitor prices.
4. **Demand Analysis:** Study historical product demand patterns.
5. **Price Analysis:** Examine product-wise price variations.
6. **Competitor Analysis:** Compare product prices with competitor prices.
7. **Pricing Recommendations:** Generate recommended prices using the project's pricing analysis methodology.
8. **Revenue Simulation:** Evaluate how different price adjustments and elasticity assumptions affect simulated revenue.
9. **Dashboard Development:** Present the analysis through an interactive Streamlit application.

## 🚀 Key Features

- Product-wise historical demand analysis.
- Product-wise pricing analysis.
- Current price vs recommended price comparison.
- Competitor price comparison.
- Dynamic pricing recommendations.
- Price elasticity analysis.
- Interactive revenue simulation.
- Product selection and filtering.
- Revenue impact visualization.
- Interactive Streamlit dashboard.

## 💻 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Random Forest Regression
- Matplotlib
- Streamlit
- Google Colab
- GitHub

## 📈 Revenue Simulation Results

The following results were obtained from different pricing simulation scenarios.

| Price Adjustment | Price Elasticity | Simulated Revenue Change |
|---|---:|---:|
| +10% | -1.00 | Approximately 0% |
| +10% | -0.50 | +4.88% |
| +10% | -2.00 | -9.09% |

These results demonstrate how different price elasticity assumptions can influence simulated revenue.

**Note:** These are model-based simulation results and do not represent guaranteed real-world revenue outcomes.

## 📊 Interactive Dashboard

The PricePulse dashboard is developed using Streamlit.

It provides:
- Total product overview.
- Average current price.
- Average competitor price.
- Product-wise pricing analysis.
- Pricing recommendation charts.
- Competitor comparison charts.
- Revenue simulation controls.
- Simulated revenue impact metrics.

Dashboard screenshots are available in the `Screenshots` folder.

## 📁 Project Structure

```text
PricePulse-Dynamic-Pricing/
│
├── PricePulseapp.py
├── Project2_Pricepulse.ipynb
├── pricepulse_pricing_recommendations.csv
├── PricePulse_Internship_Presentation.pptx
├── requirements.txt
├── README.md
│
└── Screenshots/
    └── Dashboard screenshots
```

## ▶️ How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/amruthasriamarapalli-eng/PricePulse-Dynamic-Pricing.git
```

### 2. Navigate to the Project Folder

```bash
cd PricePulse-Dynamic-Pricing
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Dashboard

```bash
streamlit run PricePulseapp.py
```

The dashboard will open in your browser.

## 🔮 Future Enhancements

- Improve pricing recommendation strategies.
- Explore advanced machine learning models.
- Incorporate real-time competitor price information.
- Improve demand forecasting capabilities.
- Add more product-level analytics.
- Explore deployment through cloud platforms.

## 🎓 Internship Project

**Organization:** Glowlogics  
**Project Name:** PricePulse – Adaptive Dynamic Pricing & Revenue Optimization Engine  
**Domain:** Artificial Intelligence and Machine Learning  
**Project Type:** Data Science / Machine Learning / Interactive Dashboard

## 👩‍💻 Author

**A.Amrutha Sri**  
B.Tech – Data Science  
Aditya University

---

⭐ If you find this project interesting, feel free to explore the repository and its implementation.
