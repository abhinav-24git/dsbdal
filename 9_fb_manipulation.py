import pandas as pd
import numpy as np

# ---------------------------------------------------
# LOAD DATASET
# ---------------------------------------------------

# Load Facebook dataset
df = pd.read_csv("dataset_Facebook.csv", sep=';')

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

print(df.isnull().sum())

# ---------------------------------------------------
# HANDLE MISSING VALUES
# ---------------------------------------------------

# Fill numerical missing values with mean
df = df.fillna(df.mean(numeric_only=True))

# Display updated dataset
print(df.head())

# ---------------------------------------------------
# DROP DUPLICATE ROWS
# ---------------------------------------------------

df = df.drop_duplicates()

# Display shape after removing duplicates
print(df.shape)

# ---------------------------------------------------
# SORT DATA
# ---------------------------------------------------

# Sort dataset by Total Interactions
sorted_df = df.sort_values(by='Total Interactions',
                           ascending=False)

print(sorted_df.head())

# ---------------------------------------------------
# FILTER DATA
# ---------------------------------------------------

# Filter posts having likes greater than 500
filtered_df = df[df['like'] > 500]

print(filtered_df)

# ---------------------------------------------------
# SELECT SPECIFIC COLUMNS
# ---------------------------------------------------

selected_columns = df[['Type',
                       'Category',
                       'like',
                       'share',
                       'comment']]

print(selected_columns.head())

# ---------------------------------------------------
# RENAME COLUMNS
# ---------------------------------------------------

renamed_df = df.rename(columns={
    'like': 'Likes',
    'share': 'Shares',
    'comment': 'Comments'
})

print(renamed_df.head())

# ---------------------------------------------------
# ADD NEW COLUMN
# ---------------------------------------------------

# Create Engagement column
df['Engagement'] = df['like'] + df['share'] + df['comment']

print(df[['like',
          'share',
          'comment',
          'Engagement']].head())

# ---------------------------------------------------
# DELETE COLUMN
# ---------------------------------------------------

# Delete Paid column
df = df.drop('Paid', axis=1)

print(df.head())

# ---------------------------------------------------
# GROUP BY OPERATION
# ---------------------------------------------------

grouped_data = df.groupby('Type')['like'].mean()

print(grouped_data)

# ---------------------------------------------------
# PIVOT TABLE
# ---------------------------------------------------

pivot_table = pd.pivot_table(df,
                             values='like',
                             index='Type',
                             aggfunc=np.mean)

print(pivot_table)

# ---------------------------------------------------
# MELT FUNCTION
# ---------------------------------------------------

melted_df = pd.melt(df,
                    id_vars=['Type'],
                    value_vars=['like', 'share', 'comment'])

print(melted_df.head())

# ---------------------------------------------------
# CONCATENATION
# ---------------------------------------------------

# Split dataset into two parts
df1 = df.head(10)
df2 = df.tail(10)

# Concatenate both dataframes
concatenated_df = pd.concat([df1, df2])

print(concatenated_df)

# ---------------------------------------------------
# MERGING DATAFRAMES
# ---------------------------------------------------

# Create sample dataframe
extra_df = pd.DataFrame({
    'Type': ['Photo', 'Status', 'Video'],
    'Popularity': ['High', 'Medium', 'High']
})

# Merge datasets
merged_df = pd.merge(df,
                     extra_df,
                     on='Type',
                     how='left')

print(merged_df.head())

# ---------------------------------------------------
# EXPORT CLEANED DATA
# ---------------------------------------------------

df.to_csv("cleaned_facebook_data.csv", index=False)

print("Facebook data manipulation completed successfully.")