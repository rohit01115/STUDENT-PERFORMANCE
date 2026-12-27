# import os

# folder = r"C:\Users\ROHIT\OneDrive\Desktop\Student performance"

# for root, dirs, files in os.walk(folder):
#     for file in files:
#         if file.endswith(('.xlsx', '.xls', '.csv')):
#             print(os.path.join(root, file))

import pandas as pd

df = pd.read_excel(r"C:\Users\ROHIT\OneDrive\Desktop\Student performance\cleaned\student-mat - Copy.xlsx")

print(df.head())

import matplotlib.pyplot as plt

df.groupby('sex')['G3'].mean().plot(kind='bar')

plt.title("Average Marks by Gender")
plt.xlabel("Gender")
plt.ylabel("Average Marks")
plt.show()
plt.savefig("average_marks_by_gender.png")


# Line graph
plt.plot(df['G1'].head(10))
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.legend()
plt.show()

# Pie chart
df['sex'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title("Gender Distribution")
plt.ylabel("")
plt.show()

# Histogram
plt.hist(df['G3'], bins=10)
plt.title("Marks Distribution")
plt.xlabel("Final Marks")
plt.ylabel("Number of Students")
plt.show()

# Scatter plot
plt.scatter(df['studytime'], df['G3'])
plt.title("Study Time vs Marks")
plt.xlabel("Study Time")
plt.ylabel("Final Marks")
plt.show()