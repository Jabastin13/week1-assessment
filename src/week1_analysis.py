#!/usr/bin/env python
# coding: utf-8

# 
# # Week 1 - Python and Data Engineering Assessment
# 
# ## Task 1 - Python Core and OOP
# 
# ## Task 2 - Files, APIs and Environment Variables
# 
# ## Task 3 - NumPy, Pandas and Matplotlib
# 
# ## Task 4 - Git and Jupyter Notebook
# 
# ### Conclusion
# 
# This project analyses employee data using Python,
# NumPy, Pandas and Matplotlib.
# 

# 

# In[1]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

print("Week 1 Assessment Notebook")


# In[2]:


get_ipython().run_line_magic('timeit', 'sum(range(1000))')


# In[3]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load employee data
df = pd.read_csv("../data/employees.csv")

# Display employee data
print("Employee Details:")
display(df)

# Average salary
print("\nAverage Salary:")
print(df["salary"].mean())

# High earners
print("\nHigh Salary Employees:")
display(df[df["salary"] > 50000])

# Department summary
print("\nDepartment Summary:")
display(
    df.groupby("department").agg(
        headcount=("id", "count"),
        average_salary=("salary", "mean"),
        maximum_salary=("salary", "max")
    )
)


# In[4]:


# Employee Salary Bar Chart

df.groupby("department")["salary"].mean().plot(
    kind="bar",
    color="skyblue"
)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.show()


# In[ ]:




