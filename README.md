# 📊 Sales Analytics System

A Python-based **Sales Analytics System** that loads, cleans, and analyzes sales data to generate meaningful business insights. This project uses **Pandas** for data processing and implements **KPI calculation**, **Top Category/State Analysis**, and **Optimization models** using **Dynamic Programming** and **Greedy Knapsack** methods.

---

## 🚀 Features

* **Data Cleaning & Preprocessing**
  Converts sales/ profit values to numeric, removes missing entries, and prepares data for analysis.

* **Key Performance Indicators (KPIs)**

  * Total Sales
  * Total Profit
  * Total Quantity Sold
  * Average Profit Margin

* **Top Performer Insights**

  * Top Categories by Sales
  * Top States by Sales

* **Optimization Models**

  * **Dynamic Programming Knapsack**: Finds best category combination under a budget.
  * **Greedy Fractional Knapsack**: Fast approximation allowing partial selections.

---

## 📁 Project Structure

```
├── Sales Dataset.csv
├── 6.py
└── README.md
```

---

## 🧠 How It Works

1. Load dataset using `load_and_clean_data()`.
2. Select options from a menu-driven interface.
3. View KPIs, top categories/states, or run optimization models.
4. Results are displayed in the console in a formatted manner.

---

## 🗃️ Schema Design

### **PRODUCT Table**

| Field       | Type          | Description         |
| ----------- | ------------- | ------------------- |
| ProductID   | INT (PK)      | Unique product ID   |
| ProductName | VARCHAR(100)  | Name of the product |
| Category    | VARCHAR(50)   | Product category    |
| Price       | DECIMAL(10,2) | Unit price          |

### **SALES Table**

| Field       | Type          | Description        |
| ----------- | ------------- | ------------------ |
| SaleID      | INT (PK)      | Unique sale entry  |
| Date        | DATE          | Sale date          |
| ProductID   | INT (FK)      | References PRODUCT |
| Quantity    | INT           | Units sold         |
| TotalAmount | DECIMAL(10,2) | Sale amount        |

---

## 📦 Requirements

Install dependencies:

```bash
pip install pandas
```

---

## ▶️ Running the Project

Run the program using:

```bash
python sales_analytics.py
```

Follow the menu prompts to analyze your sales dataset.

---

## 📝 Conclusion

This Sales Analytics System helps businesses understand performance, identify top contributors, and make data-driven decisions using optimization techniques. It provides a strong foundation for further development in business intelligence and analytics.

---

