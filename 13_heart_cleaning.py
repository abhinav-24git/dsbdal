import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

# ---------------------------------------------------
# LOAD DATASET
# ---------------------------------------------------

# Load the heart disease dataset
df = pd.read_csv("heart.csv")

# Display first 5 rows
print(df.head())

# ---------------------------------------------------
# DATASET INFORMATION
# ---------------------------------------------------

# Display dataset information
print(df.info())

# Display statistical summary
print(df.describe())

# ---------------------------------------------------
# CHECK MISSING VALUES
# ---------------------------------------------------

# Check null values in dataset
print(df.isnull().sum())

# ---------------------------------------------------
# REMOVE DUPLICATE ROWS
# ---------------------------------------------------

# Remove duplicate records
df = df.drop_duplicates()

# Display shape after removing duplicates
print(df.shape)

# ---------------------------------------------------
# CHECK DATA TYPES
# ---------------------------------------------------

# Display data types
print(df.dtypes)

# ---------------------------------------------------
# HANDLE MISSING VALUES (IF ANY)
# ---------------------------------------------------

# Fill missing numerical values using mean
df = df.fillna(df.mean(numeric_only=True))

# Display dataset after filling missing values
print(df.head())

# ---------------------------------------------------
# OUTLIER DETECTION USING IQR
# ---------------------------------------------------

# Select numerical columns
numerical_columns = ['age', 'trestbps', 'chol', 'thalach', 'oldpeak']

for column in numerical_columns:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = df[(df[column] < lower_bound) |
                  (df[column] > upper_bound)]

    print("\nOutliers in", column)
    print(outliers[[column]])

# ---------------------------------------------------
# REMOVE OUTLIERS
# ---------------------------------------------------

for column in numerical_columns:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    df = df[(df[column] >= lower_bound) &
            (df[column] <= upper_bound)]

# Display shape after removing outliers
print(df.shape)

# ---------------------------------------------------
# FEATURE SCALING
# ---------------------------------------------------

# Separate features and target variable

X = df.drop('target', axis=1)
y = df['target']

# Apply Standard Scaling

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

# Display scaled data
print(X_scaled)

# ---------------------------------------------------
# CONVERT SCALED DATA TO DATAFRAME
# ---------------------------------------------------

X_scaled_df = pd.DataFrame(X_scaled, columns=X.columns)

# Display scaled dataframe
print(X_scaled_df.head())

# ---------------------------------------------------
# SAVE CLEANED DATASET
# ---------------------------------------------------

# Save cleaned dataset into CSV file
cleaned_df = pd.concat([X_scaled_df, y.reset_index(drop=True)], axis=1)

cleaned_df.to_csv("cleaned_heart.csv", index=False)

print("Cleaned dataset saved successfully.")


# nb = GaussianNB()

# nb.fit(X_train, y_train)

# pred2 = nb.predict(X_test)

# acc2 = accuracy_score(y_test, pred2)

# print("Naive Bayes Accuracy :", acc2)