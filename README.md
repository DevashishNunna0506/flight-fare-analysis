# ✈️ Flight Fare Analysis  
### *Exploring Price Dynamics Across Global Flight Routes*

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Machine Learning](https://img.shields.io/badge/Models-Linear%20Regression%20%7C%20Random%20Forest%20%7C%20XGBoost-orange)
![Google Colab](https://img.shields.io/badge/Google%20Colab-Compatible-yellow)
![Data Analysis](https://img.shields.io/badge/Domain-Aviation%20Analytics-lightgrey)
![License: MIT](https://img.shields.io/badge/License-MIT-green)

---

## 🧭 Abstract
Airfare pricing is dynamic and complex, influenced by multiple factors including booking time, airline policies, travel duration, route popularity, and seasonality. This project employs **Business Analytics and Machine Learning** to predict airline ticket prices and analyze fare behavior. Using **Linear Regression, Random Forest, and XGBoost models**, the project uncovers key pricing patterns and provides actionable insights for **airlines, travel agencies, and consumers**.

---

## 💡 Motivation & Use Cases
Airfare volatility is a major challenge for both airlines and passengers. This project addresses:

✅ When is the best time to book a flight?  
✅ What features impact airfare the most?  
✅ Can machine learning improve airfare prediction accuracy?  
✅ How can airlines optimize revenue strategies?

**Use Case Scenarios**
- 🛫 Airlines → Revenue optimization & demand forecasting  
- 🏷️ Travel Agencies → Fare prediction assistance  
- 👨‍💻 Data Analysts → Aviation analytics case study  
- ✈️ Passengers → Smarter booking decisions  

---

## 📊 Dataset Overview
- **Size:** 100,000+ flight records  
- **Target:** `totalFare`  
- **Key Features:**

| Feature | Description |
|----------|-------------|
| daysUntilFlight | Days between booking and flight date |
| travelDuration | Flight travel duration |
| cabinClass | Economy / Business / First |
| fareType | Refundable / Non-refundable |
| stops | Number of stops |
| routePopularity | Frequency of route |
| bookingDay | Day of week flight booked |
| seatsRemaining | Available seats at booking time |

**Preprocessing Done ✅**
✔ Duplicate removal  
✔ Missing value handling  
✔ Outlier filtering  
✔ Feature encoding  
✔ Scaling  

---

## 🔧 Technologies Used
| Category | Tools |
|----------|-------|
| Language | Python |
| Environment | Google Colab, Jupyter Notebook |
| ML Libraries | Scikit-learn, XGBoost |
| Data Processing | Pandas, NumPy, Dask |
| Visualization | Matplotlib, Seaborn, Plotly |

---

## 🤖 Machine Learning Models

| Model | R² Score | MAE ($) | Notes |
|--------|---------|---------|--------|
| Linear Regression | 0.72 | 90 | Simple baseline |
| Random Forest | 0.85 | 60 | Nonlinear relationships |
| XGBoost | 0.88 | 58 | Best performance ✅ |

---

## 📈 Visual Insights (Examples)
📌 Average fare by airline  
📌 Price trends vs. booking days  
📌 Fare by cabin class  
📌 Feature importance  
📌 Seasonal price variation  

> Visualizations are available in the `/images` folder.

---

## 📂 Project Structure
