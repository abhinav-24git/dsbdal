import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
# Make sure heart.csv is in the same folder

df = pd.read_csv("heart.csv")

# Display first 5 rows
print(df.head())

# Dataset Information
print(df.info())

# Statistical Summary
print(df.describe())

# ---------------------------------------------------
# HISTOGRAM OF AGE
# ---------------------------------------------------

plt.figure(figsize=(12,6))

plt.hist(df['age'],
         bins=10,
         edgecolor='black')

plt.title("Histogram of Age")
plt.xlabel("Age")
plt.ylabel("Frequency")

plt.show()

# ---------------------------------------------------
# HISTOGRAM OF CHOLESTEROL
# ---------------------------------------------------

plt.figure(figsize=(12,6))

plt.hist(df['chol'],
         bins=10,
         edgecolor='black',
         color='orange')

plt.title("Histogram of Cholesterol")
plt.xlabel("Cholesterol")
plt.ylabel("Frequency")

plt.show()

# ---------------------------------------------------
# PIE CHART OF HEART DISEASE
# ---------------------------------------------------

target_count = df['target'].value_counts()

plt.figure(figsize=(6,6))

plt.pie(target_count.values,
        labels=['Heart Disease', 'No Heart Disease'],
        autopct='%1.1f%%',
        startangle=90)

plt.title("Pie Chart of Heart Disease")

plt.show()

# ---------------------------------------------------
# BAR PLOT OF HEART DISEASE COUNT
# ---------------------------------------------------

plt.figure(figsize=(8,6))

plt.bar(target_count.index,
        target_count.values,
        edgecolor='black')

plt.title("Bar Plot of Heart Disease")
plt.xlabel("Target")
plt.ylabel("Count")

plt.xticks([0,1], ['No Disease', 'Disease'])

plt.show()

# ---------------------------------------------------
# LINE PLOT OF CHOLESTEROL
# ---------------------------------------------------

plt.figure(figsize=(10,5))

plt.plot(df['chol'])

plt.title("Line Plot of Cholesterol")
plt.xlabel("Index")
plt.ylabel("Cholesterol")

plt.show()

# ---------------------------------------------------
# DOT PLOT OF AGE
# ---------------------------------------------------

plt.figure(figsize=(12,6))

plt.plot(df['age'],
         marker='o',
         linestyle='None')

plt.title("Dot Plot of Age")
plt.xlabel("Index")
plt.ylabel("Age")

plt.show()

# ---------------------------------------------------
# BOX PLOT OF AGE
# ---------------------------------------------------

plt.figure(figsize=(4,5))

plt.boxplot(df['age'])

plt.title("Box Plot of Age")
plt.ylabel("Age")

plt.show()

# ---------------------------------------------------
# BOX PLOT OF CHOLESTEROL
# ---------------------------------------------------

plt.figure(figsize=(4,5))

plt.boxplot(df['chol'])

plt.title("Box Plot of Cholesterol")
plt.ylabel("Cholesterol")

plt.show()

# ---------------------------------------------------
# SCATTER PLOT OF AGE
# ---------------------------------------------------

plt.figure(figsize=(6,5))

plt.scatter(df.index,
            df['age'])

plt.title("Scatter Plot of Age")
plt.xlabel("Index")
plt.ylabel("Age")

plt.show()

# ---------------------------------------------------
# SCATTER PLOT OF AGE VS CHOLESTEROL
# ---------------------------------------------------

plt.figure(figsize=(8,6))

plt.scatter(df['age'],
            df['chol'])

plt.title("Scatter Plot of Age vs Cholesterol")
plt.xlabel("Age")
plt.ylabel("Cholesterol")

plt.show()

# ---------------------------------------------------
# HISTOGRAM WITH SCATTER PLOT
# ---------------------------------------------------

plt.figure(figsize=(8,6))

# Histogram
plt.hist(df['chol'],
         bins=10,
         edgecolor='black',
         alpha=0.6)

# Scatter Plot
plt.scatter(df['chol'],
            [0.02]*len(df['chol']),
            color='red')

plt.title("Histogram with Scatter Plot")
plt.xlabel("Cholesterol")
plt.ylabel("Frequency")

plt.show()

# ---------------------------------------------------
# SCATTER PLOT WITH BOXPLOTS
# ---------------------------------------------------

fig = plt.figure(figsize=(10,8))

# Main Scatter Plot
ax_scatter = fig.add_axes([0.1, 0.1, 0.65, 0.65])

ax_scatter.scatter(df['age'],
                   df['chol'])

ax_scatter.set_xlabel('Age')
ax_scatter.set_ylabel('Cholesterol')
ax_scatter.set_title('Scatter Plot with Boxplots')

# Top Boxplot
ax_box_x = fig.add_axes([0.1, 0.77, 0.65, 0.15])

ax_box_x.boxplot(df['age'],
                 vert=False)

ax_box_x.set_xticks([])

# Right Boxplot
ax_box_y = fig.add_axes([0.77, 0.1, 0.15, 0.65])

ax_box_y.boxplot(df['chol'],
                 vert=True)

ax_box_y.set_yticks([])

plt.show()

# ---------------------------------------------------
# SEABORN SCATTER PLOT
# ---------------------------------------------------

plt.figure(figsize=(8,6))

sns.scatterplot(x=df['age'],
                y=df['chol'],
                hue=df['target'])

plt.title("Seaborn Scatter Plot")
plt.xlabel("Age")
plt.ylabel("Cholesterol")

plt.show()