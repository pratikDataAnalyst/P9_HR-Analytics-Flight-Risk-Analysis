#!/usr/bin/env python
# coding: utf-8

# In[6]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10,6)


# In[7]:


df=pd.read_csv("WA_Fn-UseC_-HR-Employee-Attrition.csv")


# In[7]:


df.head()


# In[8]:


df.shape


# In[9]:


df.columns


# In[10]:


df.info


# ### Cheking Missing values

# In[11]:


df.isnull().sum()


# In[12]:


df.duplicated().sum()


# In[13]:


df.describe()


# ### Attrition Distribution

# In[3]:


sns.countplot(x='Attrition', data=df)
plt.title("Employee Attrition Distribution")
plt.show()


# ### DEMOGRAPHIC ANALYSIS

# In[4]:


sns.histplot(df['Age'], bins=20, kde=True)
plt.title("Employee Age Distribution")
plt.show()


# ### Gender Distribution

# In[5]:


sns.countplot(x='Gender', data=df)
plt.title("Gender Distribution")
plt.show()


# ### DEPARTMENT ANALYSIS

# In[6]:


sns.countplot(x='Department', hue='Attrition', data=df)
plt.title("Department-wise Attrition")
plt.xticks(rotation=10)
plt.show()


# ### Job Role Analysis

# In[18]:


plt.figure(figsize=(20,6))

sns.countplot(
    x='JobRole',
    hue='Attrition',
    data=df
)

plt.xticks
plt.title("Job Role vs Attrition")
plt.show()


# ### SALARY ANALYSIS

# In[22]:


sns.histplot(df['MonthlyIncome'], bins=30, kde=True)
plt.title("Monthly Income Distribution")
plt.show()


# ### Salary vs Attrition

# In[23]:


sns.boxplot(x='Attrition', y='MonthlyIncome', data=df)
plt.title("Salary vs Attrition")
plt.show()


# ### OVERTIME ANALYSIS

# In[24]:


sns.countplot(x='OverTime', hue='Attrition', data=df)
plt.title("Overtime Impact on Attrition")
plt.show()


# ### PROMOTION & TENURE ANALYSIS
# Years Since Last Promotion

# In[27]:


sns.boxplot(
    x='Attrition',
    y='YearsSinceLastPromotion',
    data=df
)

plt.title("Promotion Delay vs Attrition")
plt.show()


# Years at Company

# In[28]:


sns.histplot(
    data=df,
    x='YearsAtCompany',
    hue='Attrition',
    bins=15
)

plt.title("Tenure vs Attrition")
plt.show()


# ### WORK-LIFE BALANCE

# In[32]:


sns.countplot(
    x='WorkLifeBalance',
    hue='Attrition',
    data=df
)

plt.title("Work-Life Balance vs Attrition")
plt.show()


# ### CORRELATION ANALYSIS

# In[8]:


plt.figure(figsize=(14,10))

numeric_df = df.select_dtypes(include=np.number)

sns.heatmap(
    numeric_df.corr(),
    cmap='coolwarm',
    annot=False
)

plt.title("Correlation Heatmap")
plt.show()


# ### FLIGHT RISK ANALYSIS

# In[9]:


df['RiskScore'] = 0 ##Create Risk Score


# In[10]:


df.loc[df['MonthlyIncome'] < 5000, 'RiskScore'] += 3  ##Add Risk Conditions
##Low Salary


# In[11]:


df.loc[df['OverTime'] == 'Yes', 'RiskScore'] += 2 ##overtime


# In[13]:


df.loc[df['YearsSinceLastPromotion'] > 3, 'RiskScore'] += 2 ##No Promotion


# In[14]:


df.loc[df['YearsAtCompany'] > 5, 'RiskScore'] += 1 ## long tenure


# In[15]:


### Create Risk Categories
def risk_level(score):
    if score >= 6:
        return "High Risk"
    elif score >= 3:
        return "Medium Risk"
    else:
        return "Low Risk"

df['FlightRisk'] = df['RiskScore'].apply(risk_level)


# ### Visualize Flight Risk

# In[16]:


sns.countplot(x='FlightRisk', data=df)

plt.title("Employee Flight Risk Distribution")
plt.show()


# ## Key Findings

# #### 1. Employees working overtime showed significantly higher attrition rates, indicating burnout and work-life imbalance as major retention challenges.
# 
# #### 2. Lower-income employees demonstrated higher resignation tendencies, highlighting the strong impact of compensation on employee retention.
# 
# #### 3. Employees with longer gaps since their last promotion were more likely to fall into higher flight-risk categories.
# 
# #### 4. Laboratory Technicians, Sales Executives, and Research Scientists showed comparatively higher attrition levels among all job roles.
# 
# #### 5. Work-life balance dissatisfaction showed a noticeable relationship with employee resignation patterns.
# 
# #### 6. The Flight Risk framework successfully identified employees at high risk of leaving based on overtime, salary imbalance, and promotion delays.
# 

# ##  Business Recommendations

# #### 1. Reduce employee overtime by balancing workload and hiring support staff where necessary to prevent burnout and improve retention.
# 
# #### 2. Provide faster promotion opportunities and clear career growth paths for employees to reduce dissatisfaction and resignation risk.
# 
# #### 3. Review employee salaries regularly and align compensation with market standards to improve employee satisfaction and loyalty.
# 
# #### 4. Improve work-life balance through flexible policies, employee wellness programs, and better team management practices.
# 
# #### 5. Use the Flight Risk analysis system to identify employees who may leave the company and take proactive retention actions before resignation occurs.
# 

# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:




