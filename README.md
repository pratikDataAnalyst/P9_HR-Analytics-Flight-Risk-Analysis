# HR Analytics: The Great Resignation vs. The Great Stay

## Project Overview
Employee attrition is one of the biggest challenges organizations face today. Replacing an employee can cost companies significant time, money, and productivity.  

This project focuses on analyzing employee attrition patterns and identifying workforce retention risks using Exploratory Data Analysis (EDA) techniques in Python.

The project also introduces a unique **Flight Risk Intelligence Framework** to identify employees who are at higher risk of leaving the organization based on factors such as overtime, salary imbalance, promotion delays, and tenure.

---

# Business Problem
Organizations struggle with:
- High employee turnover
- Rising hiring and onboarding costs
- Burnout due to overtime
- Promotion dissatisfaction
- Work-life balance challenges

The goal of this project is to uncover the major factors influencing employee attrition and provide data-driven business recommendations to improve employee retention.

---

# Project Objectives
- Analyze employee attrition patterns
- Identify key factors influencing resignations
- Study salary, overtime, promotion, and work-life balance impact
- Perform workforce correlation analysis
- Develop a Flight Risk Intelligence Framework
- Generate business recommendations for HR teams

---

# Dataset Information
Dataset Used:
- IBM HR Analytics Employee Attrition & Performance Dataset

Dataset includes:
- Employee demographics
- Salary information
- Department & Job Role
- Promotion history
- Work-life balance
- Overtime details
- Attrition status

---

# Tools & Technologies Used
- Jupyter Notebook
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

---

# Project Workflow

## 1. Data Cleaning
- Checked missing values
- Verified duplicate records
- Validated dataset structure
- Performed statistical summary analysis

## 2. Exploratory Data Analysis (EDA)
Performed detailed analysis on:
- Employee Attrition Distribution
- Department-wise Attrition
- Job Role Analysis
- Salary vs Attrition
- Overtime Impact
- Promotion Delay Analysis
- Tenure Analysis
- Work-Life Balance Analysis
- Correlation Heatmap

## 3. Flight Risk Analysis
Developed a custom employee risk-scoring framework to classify employees into:
- Low Risk
- Medium Risk
- High Risk

based on:
- Salary level
- Overtime burden
- Promotion gap
- Company tenure

---

# Key Findings
1. Employees working overtime showed significantly higher attrition rates.

2. Lower-income employees demonstrated higher resignation tendencies.

3. Employees with longer promotion gaps were more likely to fall into higher flight-risk categories.

4. Laboratory Technicians, Sales Executives, and Research Scientists showed comparatively higher attrition levels.

5. Work-life balance dissatisfaction showed a noticeable relationship with employee resignation patterns.

6. The Flight Risk framework successfully identified employees at high risk of leaving.

---

# Business Recommendations
1. Reduce excessive overtime dependency to improve employee well-being and retention.

2. Provide faster promotion opportunities and clear career growth paths.

3. Review employee salaries regularly and align compensation with market standards.

4. Improve work-life balance through employee wellness and flexible work policies.

5. Use Flight Risk analysis to proactively identify and retain high-risk employees.

---

# Project Structure

HR-Analytics-Flight-Risk-Analysis/
│
├── data/
│ └── WA_Fn-UseC_-HR-Employee-Attrition.csv
│
├── images/
│
├── notebooks/
│ └── HR_Analytics_EDA.ipynb
│
├── README.md
├── requirements.txt
└── HR_Analysis.py

---

# Sample Visualizations

## Correlation Heatmap
<img width="1032" height="787" alt="HEATMAP" src="https://github.com/user-attachments/assets/04dcf513-3a2a-437f-b084-f6e2604a4221" />
Analyzed relationships between salary, tenure, promotions, and job level.

## Overtime Impact Analysis
<img width="772" height="443" alt="OVERTIME" src="https://github.com/user-attachments/assets/cdadb4d0-9fa0-4ece-b61c-29addbb589c7" />
Identified strong relationship between overtime and employee attrition.

## Flight Risk Distribution
<img width="742" height="462" alt="FlightRisk" src="https://github.com/user-attachments/assets/ced65441-d58c-4290-8f5d-966614add15f" />
Classified employees into risk categories based on workforce indicators.

---

# Conclusion
This project demonstrates how HR analytics can help organizations understand employee attrition patterns and improve workforce retention using data-driven decision-making.

The analysis highlights the importance of compensation, promotions, overtime management, and employee well-being in building long-term employee retention strategies.

---

# Author
Pratik Ghadigaonkar

- LinkedIn: https://www.linkedin.com/in/pratik-ghadigaonkar-dataanalyst24
