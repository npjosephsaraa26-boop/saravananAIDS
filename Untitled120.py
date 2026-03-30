#!/usr/bin/env python
# coding: utf-8

# In[6]:


import matplotlib.pyplot as plt
labels = ["apple","banana","cherry","mango"]
sizes = ["30","25","20","25"]
plt.pie( sizes, labels =labels,autopct ='%1.1f%%',startangle =90)
plt.title("fruit distribution")
plt.show()


# In[12]:


import matplotlib.pyplot as plt
labels =["chrome", "firebox","edge","safari"]
sizes = ["65","20","10","5"]
plt.pie (sizes,labels=labels,autopct ='%1.1f%%',startangle = 200)
plt.title("brower usage distribution")
plt.show()


# In[31]:


import matplotlib.pyplot as plt
students = ["A","B","C","D"]
marks = ["78","85","90","88"]
plt.bar( students , marks)
plt.title("students marks analysis ")
plt.xlabel("students")
plt.ylabel("marks")
plt.grid()
plt.show()


# In[ ]:




