'''You are working with the Titanic dataset, which has 
891 rows and columns including sex, pclass, age, fare, 
embarked, and survived. The dataset has 177 missing values 
in the age column (approximately 20% of records).

Your task is to write a complete Python script using Pandas 
that performs the following data analysis pipeline:'''

#Requirements:
#Load the Titanic dataset from a CSV file called titanic.csv using read_csv
import pandas as pd
# Load the Titanic dataset
df = pd.read_csv('titanic.csv')

# Filter female passengers in Pclass 1 or 2
filtered_df = df[
    (df["Sex"] == "female") &
    (df["Pclass"].isin([1, 2]))
]

# Fill missing Age values with 30
filtered_df["Age"] = filtered_df["Age"].fillna(30)

# Sort by Fare in descending order
filtered_df = filtered_df.sort_values(
    by="Fare",
    ascending=False
)


# Reset index
filtered_df = filtered_df.reset_index(drop=True)

# Add new column
filtered_df["fare_group"] = "high"

# Save to new CSV file
filtered_df.to_csv(
    "female_upper_class.csv",
    index=False
)

# Display first 5 rows
print(filtered_df.head())