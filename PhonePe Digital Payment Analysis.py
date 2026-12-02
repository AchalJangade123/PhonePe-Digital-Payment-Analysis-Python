#!/usr/bin/env python
# coding: utf-8

# In[23]:


import pandas as pd


# # Data Loading and Understanding

# In[25]:


#Load each dataset and display its structure
# Load the state transaction and users dataset
df = pd.read_excel(
    "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx",
    sheet_name="State_Txn and Users"
)

# Display the first five rows
df.head(5)


# In[26]:


# Load the state transaction split dataset
df = pd.read_excel(
    "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx",
    sheet_name="State_TxnSplit"
)

# Display the bottom 10 rows
df.tail(10)


# In[13]:


State_DeviceData = pd.read_excel(
    r"C:\Users\Achal\Downloads\Case Study- PhonePe Digital Payments\phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx",
    sheet_name="State_DeviceData"
)
State_DeviceData.head()


# In[19]:


District_Txn_and_Users = pd.read_excel(
    r"C:\Users\Achal\Downloads\Case Study- PhonePe Digital Payments\phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx",
    sheet_name="District_Txn and Users"
)
District_Txn_and_Users.head()


# In[17]:


District_Demographics = pd.read_excel(
    r"C:\Users\Achal\Downloads\Case Study- PhonePe Digital Payments\phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx",
    sheet_name="District Demographics"
)
District_Demographics.head()


# In[21]:


# Load the Excel dataset
df = pd.read_excel("phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx",
                   sheet_name="State_Txn and Users")

# Display 10 rows from the middle
mid = len(df) // 2
df.iloc[mid-5:mid+5]


# In[22]:


import pandas as pd

# Load the district transaction and users dataset
df = pd.read_excel(
    "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx",
    sheet_name="District_Txn and Users"
)

# Display first 10 rows
print("First 10 Rows:")
display(df.head(10))

# Display last 10 rows
print("Last 10 Rows:")
display(df.tail(10))


# In[27]:


# Load the district demographics dataset
df = pd.read_excel(
    "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx",
    sheet_name="District Demographics"
)

# Display every tenth row
df.iloc[::10]


# # Display basic statistics and data types for each dataset.

# In[29]:


#For each dataset, display the summary statistics (mean, median, STD, etc.) for numerical columns

import pandas as pd

# Excel workbook path
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# List of datasets
sheets = [
    "State_Txn and Users",
    "State_TxnSplit",
    "State_DeviceData",
    "District_Txn and Users",
    "District Demographics"
]

# Display summary statistics for numerical columns
for sheet in sheets:

    print("\n" + "=" * 60)
    print("Dataset:", sheet)
    print("=" * 60)

    df = pd.read_excel(file_path, sheet_name=sheet)

    # Select numerical columns
    numerical_df = df.select_dtypes(include="number")

    # Calculate summary statistics
    summary = numerical_df.describe().T

    # Add median
    summary["median"] = numerical_df.median()

    # Display results
    display(summary)


# In[30]:


#Display the data types of each column in each dataset
import pandas as pd

# Excel workbook path
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# List of datasets
sheets = [
    "State_Txn and Users",
    "State_TxnSplit",
    "State_DeviceData",
    "District_Txn and Users",
    "District Demographics"
]

# Display data types for each dataset
for sheet in sheets:

    print("\n" + "=" * 60)
    print("Dataset:", sheet)
    print("=" * 60)

    df = pd.read_excel(file_path, sheet_name=sheet)

    # Display column names and their data types
    display(df.dtypes.to_frame(name="Data Type"))


# # Check for missing Values

# In[31]:


import pandas as pd

# Excel workbook path
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# List of datasets
sheets = [
    "State_Txn and Users",
    "State_TxnSplit",
    "State_DeviceData",
    "District_Txn and Users",
    "District Demographics"
]

# Check for missing values in each dataset
for sheet in sheets:

    print("\n" + "=" * 60)
    print("Dataset:", sheet)
    print("=" * 60)

    df = pd.read_excel(file_path, sheet_name=sheet)

    # Count missing values in each column
    missing_values = df.isnull().sum()

    display(missing_values.to_frame(name="Missing Values"))

    # Display total missing values
    print("Total Missing Values:", missing_values.sum())


# In[32]:


#Calculate the percentage of missing values for each column that has missing values.

import pandas as pd

# Excel workbook path
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# List of datasets
sheets = [
    "State_Txn and Users",
    "State_TxnSplit",
    "State_DeviceData",
    "District_Txn and Users",
    "District Demographics"
]

# Calculate missing value percentages
for sheet in sheets:

    print("\n" + "=" * 60)
    print("Dataset:", sheet)
    print("=" * 60)

    df = pd.read_excel(file_path, sheet_name=sheet)

    # Calculate missing value percentage for each column
    missing_percentage = (df.isnull().mean() * 100)

    # Display only columns having missing values
    missing_percentage = missing_percentage[missing_percentage > 0]

    if not missing_percentage.empty:
        display(missing_percentage.to_frame(name="Missing Value Percentage"))
    else:
        print("No missing values found.")


# In[33]:


#Highlight which column has the highest percentage of missing values in each dataset.

import pandas as pd

# Excel workbook path
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# List of datasets
sheets = [
    "State_Txn and Users",
    "State_TxnSplit",
    "State_DeviceData",
    "District_Txn and Users",
    "District Demographics"
]

# Identify the column with the highest missing value percentage
for sheet in sheets:

    print("\n" + "=" * 60)
    print("Dataset:", sheet)
    print("=" * 60)

    df = pd.read_excel(file_path, sheet_name=sheet)

    # Calculate missing value percentages
    missing_percentage = df.isnull().mean() * 100

    # Filter columns with missing values
    missing_percentage = missing_percentage[missing_percentage > 0]

    if not missing_percentage.empty:

        highest_column = missing_percentage.idxmax()
        highest_percentage = missing_percentage.max()

        print("Column with highest missing values:", highest_column)
        print("Missing Value Percentage:", round(highest_percentage, 2), "%")

    else:
        print("No missing values found.")


# # Create a summary

# In[34]:


#Calculate the total number of states and the total number of districts

import pandas as pd

# Excel workbook path
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# Load state-wise and district-wise datasets
state_df = pd.read_excel(file_path, sheet_name="State_Txn and Users")
district_df = pd.read_excel(file_path, sheet_name="District_Txn and Users")

# Calculate unique states and districts
total_states = state_df["State"].nunique()
total_districts = district_df["District"].nunique()

# Display results
print("Total Number of States:", total_states)
print("Total Number of Districts:", total_districts)


# In[35]:


#Identify the state with the highest number of districts
import pandas as pd

# Excel workbook path
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# Load district transaction and users dataset
df = pd.read_excel(file_path, sheet_name="District_Txn and Users")

# Count unique districts for each state
district_count = df.groupby("State")["District"].nunique()

# Identify the state with the highest number of districts
highest_state = district_count.idxmax()
highest_count = district_count.max()

# Display result
print("State with the highest number of districts:", highest_state)
print("Total number of districts:", highest_count)

# Display top 5 states by district count
display(district_count.sort_values(ascending=False).head(5))


# # Exploratory Data Analysis

# # Analyze transaction trends over the years for each state

# In[36]:


#Calculate the total number of transactions and total transaction amount for each state over the years.Display the result in a tabular format
import pandas as pd

# Excel workbook path
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# Load state transaction and users dataset
df = pd.read_excel(file_path, sheet_name="State_Txn and Users")

# Calculate total transactions and transaction amount for each state
state_summary = df.groupby("State").agg(
    Total_Transactions=("Transactions", "sum"),
    Total_Transaction_Amount=("Amount (INR)", "sum")
).reset_index()

# Sort by total transactions in descending order
state_summary = state_summary.sort_values(
    by="Total_Transactions", ascending=False
)

# Display result in tabular format
display(state_summary)


# In[37]:


#Identify the top five states with the highest transaction volumes and the top five states with the lowest transaction volumes. Display the results.
import pandas as pd

# Excel workbook path
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# Load state transaction and users dataset
df = pd.read_excel(file_path, sheet_name="State_Txn and Users")

# Calculate total transactions for each state
state_transactions = df.groupby("State")["Transactions"].sum()

# Top 5 states with highest transaction volumes
top_5_states = state_transactions.nlargest(5).reset_index()

# Bottom 5 states with lowest transaction volumes
bottom_5_states = state_transactions.nsmallest(5).reset_index()

# Display results
print("Top 5 States with Highest Transaction Volumes:")
display(top_5_states)

print("Top 5 States with Lowest Transaction Volumes:")
display(bottom_5_states)


# # Identify the most common transaction types in each state and quarter.

# In[38]:


#For each state and quarter, determine the most frequent transaction type. Display the results in a tabular format

import pandas as pd

# Excel workbook path
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# Load state transaction split dataset
df = pd.read_excel(file_path, sheet_name="State_TxnSplit")

# Find the most frequent transaction type for each state and quarter
most_frequent = (
    df.loc[df.groupby(["State", "Year", "Quarter"])["Transactions"].idxmax()]
    [["State", "Year", "Quarter", "Transaction Type", "Transactions"]]
    .sort_values(["State", "Year", "Quarter"])
    .reset_index(drop=True)
)

# Display results in tabular format
display(most_frequent)


# # Determine the device brand with the highest number of registered users in each state.

# In[40]:


#Identify the device brand with the highest number of registered users in each state. Display the results in a tabular format.

import pandas as pd

# Excel workbook path
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# Load state device data
df = pd.read_excel(file_path, sheet_name="State_DeviceData")

# Calculate total users for each device brand in each state
brand_users = df.groupby(["State", "Brand"])["Registered Users"].sum().reset_index()

# Identify the device brand with the highest count in each state
top_brands = (
    brand_users.loc[brand_users.groupby("State")["Registered Users"].idxmax()]
    .rename(columns={"Brand": "Top Device Brand", "Registered Users": "Total Registered Users"})
    .sort_values("State")
    .reset_index(drop=True)
)

# Display results in tabular format
display(top_brands)


# # Create a list of the top district per state based on population

# In[41]:


#For each state, identify the district with the highest population. Display the results in a tabular format.

import pandas as pd

# Load district demographics dataset
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

df = pd.read_excel(file_path, sheet_name="District Demographics")

# Find the district with the highest population in each state
top_districts = df.loc[
    df.groupby("State")["Population"].idxmax()
]

# Select required columns and sort by state
result = top_districts[
    ["State", "District", "Population"]
].sort_values(by="State").reset_index(drop=True)

# Display results
display(result)


# In[42]:


#Create a column chart depicting the district with the highest population for each state

import pandas as pd
import matplotlib.pyplot as plt

# Load district demographics dataset
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

df = pd.read_excel(file_path, sheet_name="District Demographics")

# Find the district with the highest population in each state
top_districts = df.loc[
    df.groupby("State")["Population"].idxmax()
]

# Sort by population in descending order
top_districts = top_districts.sort_values(
    by="Population", ascending=False
)

# Create column chart
plt.figure(figsize=(16, 7))

plt.bar(
    top_districts["State"],
    top_districts["Population"]
)

# Add chart title and labels
plt.title("District with the Highest Population in Each State")
plt.xlabel("State")
plt.ylabel("Population")

# Rotate state names for readability
plt.xticks(rotation=90)

plt.tight_layout()
plt.show()


# # Calculate the average transaction value (ATV) for each state

# In[43]:


#Compute the average transaction value for each state. Display the results in a tabular format.

import pandas as pd

# Load state transaction and users dataset
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

df = pd.read_excel(file_path, sheet_name="State_Txn and Users")

# Calculate average transaction value for each state
result = df.groupby("State").agg(
    Average_Transaction_Value=("ATV (INR)", "mean")
).reset_index()

# Round values to 2 decimal places
result["Average_Transaction_Value"] = result[
    "Average_Transaction_Value"
].round(2)

# Sort results in descending order
result = result.sort_values(
    by="Average_Transaction_Value", ascending=False
)

# Display results
display(result)


# In[44]:


#Identify the top five states with the highest ATV and the top five states with the lowest ATV. Display the results

import pandas as pd

# Load state transaction and users dataset
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

df = pd.read_excel(file_path, sheet_name="State_Txn and Users")

# Calculate average ATV for each state
state_atv = df.groupby("State")["ATV (INR)"].mean()

# Top 5 states with highest ATV
top_5_atv = state_atv.nlargest(5).reset_index()

# Bottom 5 states with lowest ATV
bottom_5_atv = state_atv.nsmallest(5).reset_index()

# Round ATV values
top_5_atv["ATV (INR)"] = top_5_atv["ATV (INR)"].round(2)
bottom_5_atv["ATV (INR)"] = bottom_5_atv["ATV (INR)"].round(2)

# Display results
print("Top 5 States with Highest ATV:")
display(top_5_atv)

print("Top 5 States with Lowest ATV:")
display(bottom_5_atv)


# # Analyze app usage Trends

# In[45]:


#Calculate the total number of app opens over the years and quarters for each state. Display the result in a tabular format.

import pandas as pd

# Load state transaction and users dataset
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

df = pd.read_excel(file_path, sheet_name="State_Txn and Users")

# Calculate total app opens for each state
state_app_opens = df.groupby("State").agg(
    Total_App_Opens=("App Opens", "sum")
).reset_index()

# Sort by total app opens in descending order
state_app_opens = state_app_opens.sort_values(
    by="Total_App_Opens", ascending=False
)

# Display results
display(state_app_opens)


# In[46]:


#Identify trends in app usage by creating a line plot showing the number of app opens over time for a selected state

import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"
df = pd.read_excel(file_path, sheet_name="State_Txn and Users")

# Select a state
selected_state = "Maharashtra"  # Change the state name as required

# Filter data for the selected state
state_data = df[df["State"] == selected_state].copy()

# Sort data by year and quarter
state_data = state_data.sort_values(["Year", "Quarter"])

# Create time labels
state_data["Period"] = (
    state_data["Year"].astype(str) + " Q" +
    state_data["Quarter"].astype(str)
)

# Create line plot
plt.figure(figsize=(12, 6))
plt.plot(
    state_data["Period"],
    state_data["App Opens"],
    marker="o",
    linewidth=2
)

plt.title(f"App Opens Trend Over Time - {selected_state}")
plt.xlabel("Year and Quarter")
plt.ylabel("Number of App Opens")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()


# # Distribution of Transaction Types

# In[48]:


#Create a bar chart showing the distribution of different transaction types for each state for the most recent quarter in the dataset.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"
df = pd.read_excel(file_path, sheet_name="State_TxnSplit")

# Identify the most recent year and quarter
latest_year = df["Year"].max()
latest_quarter = df[df["Year"] == latest_year]["Quarter"].max()

# Filter data for the most recent quarter
latest_data = df[
    (df["Year"] == latest_year) &
    (df["Quarter"] == latest_quarter)
]

# Aggregate transactions by state and transaction type
transaction_distribution = latest_data.groupby(
    ["State", "Transaction Type"]
)["Transactions"].sum().reset_index()

# Create grouped bar chart
plt.figure(figsize=(16, 8))

sns.barplot(
    data=transaction_distribution,
    x="State",
    y="Transactions",
    hue="Transaction Type"
)

plt.title(f"Transaction Type Distribution by State - Q{latest_quarter} {latest_year}")
plt.xlabel("State")
plt.ylabel("Number of Transactions")
plt.xticks(rotation=90)
plt.legend(title="Transaction Type")
plt.tight_layout()
plt.show()


# # Find the unique mapping between district name and district code
# 

# In[49]:


#Identify the unique mapping between district names and district codes from the dataset

import pandas as pd

# Load the dataset
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"
df = pd.read_excel(file_path, sheet_name="District_Txn and Users")

# Get unique district name and code combinations
district_mapping = df[["District", "Code"]].drop_duplicates()

# Sort the mapping alphabetically
district_mapping = district_mapping.sort_values(
    by="District"
).reset_index(drop=True)

# Display the result
display(district_mapping)

# Count unique district mappings
print("Total unique district mappings:", len(district_mapping))


# In[50]:


#Create a CSV file containing the unique district names and district code mappings

import pandas as pd

# Load the dataset (safe even if run standalone)
file_path = r"C:\Users\Achal\Downloads\Case Study- PhonePe Digital Payments\phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"
df = pd.read_excel(file_path, sheet_name="District_Txn and Users")

# Get unique district name and code combinations and sort alphabetically
district_mapping = (
    df[["District", "Code"]]
    .drop_duplicates()
    .sort_values(by="District")
    .reset_index(drop=True)
)

# Save to CSV without the pandas index column
output_csv = "district_code_mapping.csv"
district_mapping.to_csv(output_csv, index=False)

print(f"Saved {len(district_mapping)} unique district mappings to {output_csv}")


# In[51]:


#Export the csv file
from IPython.display import FileLink

# Generates a clickable link to download the CSV file directly to your browser's Downloads folder
FileLink("district_code_mapping.csv")


# # Data Quality checks

# # Ensure data consistency across state and district levels

# In[52]:


#For each state, calculate the total number of transactions, total transaction amount, and total registered users by summing up the values from the district-level data
import pandas as pd

# Load the dataset
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"
df = pd.read_excel(file_path, sheet_name="District_Txn and Users")

# Calculate state-wise totals
state_summary = df.groupby("State").agg(
    Total_Transactions=("Transactions", "sum"),
    Total_Transaction_Amount=("Amount (INR)", "sum"),
    Total_Registered_Users=("Registered Users", "sum")
).reset_index()

# Sort by total transactions in descending order
state_summary = state_summary.sort_values(
    by="Total_Transactions",
    ascending=False
)

# Display the results
display(state_summary)


# In[53]:


#Compare the results with the corresponding values at the state level to ensure they match.

import pandas as pd
import numpy as np

file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# Load district-level data
district_df = pd.read_excel(
    file_path,
    sheet_name="District_Txn and Users"
)

# Load state-level data
state_df = pd.read_excel(
    file_path,
    sheet_name="State_Txn and Users"
)

# Aggregate district-level values by state
district_summary = district_df.groupby("State").agg(
    District_Transactions=("Transactions", "sum"),
    District_Amount=("Amount (INR)", "sum"),
    District_Users=("Registered Users", "sum")
).reset_index()

# Aggregate state-level values by state
state_summary = state_df.groupby("State").agg(
    State_Transactions=("Transactions", "sum"),
    State_Amount=("Amount (INR)", "sum"),
    State_Users=("Registered Users", "sum")
).reset_index()

# Merge both summaries
comparison = pd.merge(
    district_summary,
    state_summary,
    on="State",
    how="outer",
    indicator=True
)

# Calculate differences
comparison["Transaction_Difference"] = (
    comparison["District_Transactions"] -
    comparison["State_Transactions"]
)

comparison["Amount_Difference"] = (
    comparison["District_Amount"] -
    comparison["State_Amount"]
)

comparison["Users_Difference"] = (
    comparison["District_Users"] -
    comparison["State_Users"]
)

# Check whether values match
comparison["Transactions_Match"] = np.isclose(
    comparison["District_Transactions"],
    comparison["State_Transactions"]
)

comparison["Amount_Match"] = np.isclose(
    comparison["District_Amount"],
    comparison["State_Amount"],
    rtol=1e-9,
    atol=0.01
)

comparison["Users_Match"] = np.isclose(
    comparison["District_Users"],
    comparison["State_Users"]
)

# Display comparison results
display(comparison)

# Display overall matching status
print("Transactions match:", comparison["Transactions_Match"].all())
print("Transaction amounts match:", comparison["Amount_Match"].all())
print("Registered users match:", comparison["Users_Match"].all())


# In[54]:


#Display any discrepancies found between the district level and state level data

import pandas as pd
import numpy as np

file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# Load district-level and state-level datasets
district_df = pd.read_excel(file_path, sheet_name="District_Txn and Users")
state_df = pd.read_excel(file_path, sheet_name="State_Txn and Users")

# Calculate district-level totals by state
district_summary = district_df.groupby("State").agg(
    District_Transactions=("Transactions", "sum"),
    District_Amount=("Amount (INR)", "sum"),
    District_Users=("Registered Users", "sum")
).reset_index()

# Calculate state-level totals by state
state_summary = state_df.groupby("State").agg(
    State_Transactions=("Transactions", "sum"),
    State_Amount=("Amount (INR)", "sum"),
    State_Users=("Registered Users", "sum")
).reset_index()

# Compare both datasets
comparison = pd.merge(
    district_summary,
    state_summary,
    on="State",
    how="outer",
    indicator=True
)

# Calculate differences
comparison["Transaction_Difference"] = (
    comparison["District_Transactions"] - comparison["State_Transactions"]
)
comparison["Amount_Difference"] = (
    comparison["District_Amount"] - comparison["State_Amount"]
)
comparison["Users_Difference"] = (
    comparison["District_Users"] - comparison["State_Users"]
)

# Identify discrepancies
discrepancies = comparison[
    (comparison["_merge"] != "both") |
    ~np.isclose(comparison["District_Transactions"],
                comparison["State_Transactions"], equal_nan=True) |
    ~np.isclose(comparison["District_Amount"],
                comparison["State_Amount"], rtol=1e-9,
                atol=0.01, equal_nan=True) |
    ~np.isclose(comparison["District_Users"],
                comparison["State_Users"], equal_nan=True)
]

# Display discrepancies
if discrepancies.empty:
    print("No discrepancies found. District-level and state-level totals match.")
else:
    display(discrepancies)


# # Data Merging and Advanced Analysis
# Ratio of users to population by state

# In[55]:


# Merge the state_Txn and users data set with the district demographics data set to calculate the ratio of registered users to the population for each state. Display the results in a tabular format

import pandas as pd

file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# Load datasets
state_df = pd.read_excel(
    file_path,
    sheet_name="State_Txn and Users"
)

demographics_df = pd.read_excel(
    file_path,
    sheet_name="District Demographics"
)

# Get the latest year and quarter
latest_year = state_df["Year"].max()
latest_quarter = state_df.loc[
    state_df["Year"] == latest_year, "Quarter"
].max()

# Filter the latest state-level records
latest_state_data = state_df[
    (state_df["Year"] == latest_year) &
    (state_df["Quarter"] == latest_quarter)
][["State", "Registered Users"]]

# Calculate total population for each state
state_population = demographics_df.groupby("State").agg(
    Total_Population=("Population", "sum")
).reset_index()

# Merge state users and population data
merged_data = pd.merge(
    latest_state_data,
    state_population,
    on="State",
    how="inner"
)

# Calculate registered users-to-population ratio
merged_data["User_Population_Ratio"] = (
    merged_data["Registered Users"] /
    merged_data["Total_Population"]
)

# Calculate percentage
merged_data["User_Population_Percentage"] = (
    merged_data["User_Population_Ratio"] * 100
)

# Display results in tabular format
result = merged_data[
    ["State", "Registered Users", "Total_Population",
     "User_Population_Ratio", "User_Population_Percentage"]
].sort_values(
    by="User_Population_Percentage",
    ascending=False
)

display(result.round(4))


# In[56]:


#Create a column chart depicting the ratio of users to population by state

import pandas as pd
import matplotlib.pyplot as plt

file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# Load datasets
state_df = pd.read_excel(file_path, sheet_name="State_Txn and Users")
demographics_df = pd.read_excel(file_path, sheet_name="District Demographics")

# Identify latest year and quarter
latest_year = state_df["Year"].max()
latest_quarter = state_df.loc[
    state_df["Year"] == latest_year, "Quarter"
].max()

# Filter latest registered users data
latest_state_data = state_df[
    (state_df["Year"] == latest_year) &
    (state_df["Quarter"] == latest_quarter)
][["State", "Registered Users"]]

# Calculate total population by state
state_population = demographics_df.groupby("State").agg(
    Total_Population=("Population", "sum")
).reset_index()

# Merge datasets
merged_data = pd.merge(
    latest_state_data,
    state_population,
    on="State",
    how="inner"
)

# Calculate user-to-population ratio
merged_data["User_Population_Ratio"] = (
    merged_data["Registered Users"] /
    merged_data["Total_Population"]
)

# Sort by ratio
merged_data = merged_data.sort_values(
    by="User_Population_Ratio",
    ascending=False
)

# Create column chart
plt.figure(figsize=(15, 7))

plt.bar(
    merged_data["State"],
    merged_data["User_Population_Ratio"]
)

plt.title(
    f"Registered Users to Population Ratio by State "
    f"(Q{latest_quarter} {latest_year})"
)
plt.xlabel("State")
plt.ylabel("Registered Users / Population Ratio")
plt.xticks(rotation=90)
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.show()


# # Correlate population density with transaction volume

# In[57]:


#Merge the District_Txn and users dataset with the district demographics dataset

import pandas as pd

file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# Load datasets
district_txn_df = pd.read_excel(
    file_path,
    sheet_name="District_Txn and Users"
)

demographics_df = pd.read_excel(
    file_path,
    sheet_name="District Demographics"
)

# Merge datasets using State and District
merged_df = pd.merge(
    district_txn_df,
    demographics_df,
    on=["State", "District"],
    how="inner"
)

# Display first 10 rows
display(merged_df.head(10))

# Display merged dataset information
print("Merged Dataset Shape:", merged_df.shape)
print("\nColumn Names:")
print(merged_df.columns.tolist())


# In[59]:


#Calculate the correlation between population density and transaction volume

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

file_path = r"C:\Users\Achal\Downloads\Case Study- PhonePe Digital Payments\phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# Load datasets
district_txn_df = pd.read_excel(file_path, sheet_name="District_Txn and Users")
demographics_df = pd.read_excel(file_path, sheet_name="District Demographics")

# Merge datasets
merged_df = pd.merge(district_txn_df, demographics_df, on=["State", "District"], how="inner")

# Aggregate transaction volume by district
district_summary = merged_df.groupby(["State", "District"]).agg(
    Total_Transactions=("Transactions", "sum"),
    Population_Density=("Density", "first")
).reset_index()

# Calculate Pearson correlation
correlation = district_summary[["Population_Density", "Total_Transactions"]].corr().iloc[0, 1]

print("Correlation between Population Density and Transaction Volume:")
print(round(correlation, 4))

# Create scatter plot
plt.figure(figsize=(10, 6))
sns.regplot(data=district_summary, x="Population_Density", y="Total_Transactions", scatter_kws={"alpha": 0.6})

plt.title("Population Density vs Transaction Volume")
plt.xlabel("Population Density")
plt.ylabel("Total Transactions")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()




# In[61]:


#Create a scatter plot to visualize the correlation between population density and transaction volume

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# Load datasets
district_txn_df = pd.read_excel(file_path, sheet_name="District_Txn and Users")
demographics_df = pd.read_excel(file_path, sheet_name="District Demographics")

# Merge datasets
merged_df = pd.merge(district_txn_df, demographics_df, on=["State", "District"], how="inner")

# Aggregate transaction volume by district
district_summary = merged_df.groupby(["State", "District"]).agg(
    Total_Transactions=("Transactions", "sum"),
    Population_Density=("Density", "first")
).reset_index()

# Create scatter plot
plt.figure(figsize=(10, 6))
sns.regplot(
    data=district_summary,
    x="Population_Density",
    y="Total_Transactions",
    scatter_kws={"alpha": 0.6},
    line_kws={"color": "red"}
)

plt.title("Population Density vs Transaction Volume")
plt.xlabel("Population Density")
plt.ylabel("Total Transaction Volume")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()

# Calculate correlation
correlation = district_summary[["Population_Density", "Total_Transactions"]].corr().iloc[0, 1]
print("Pearson Correlation:", round(correlation, 4))
 


# # Average Transaction amount per user

# In[62]:


#Merge relevant datasets to calculate the average transaction amount per user for each state. Display the results in a tabular format

import pandas as pd

file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# Load state-level dataset
state_df = pd.read_excel(
    file_path,
    sheet_name="State_Txn and Users"
)

# Calculate total transaction amount and registered users by state
state_summary = state_df.groupby("State").agg(
    Total_Transaction_Amount=("Amount (INR)", "sum"),
    Total_Registered_Users=("Registered Users", "sum")
).reset_index()

# Calculate average transaction amount per user
state_summary["Average_Transaction_Amount_Per_User"] = (
    state_summary["Total_Transaction_Amount"] /
    state_summary["Total_Registered_Users"]
)

# Sort results
state_summary = state_summary.sort_values(
    by="Average_Transaction_Amount_Per_User",
    ascending=False
)

# Display results
display(state_summary.round(2))


# In[63]:


#Identify the top five states with the highest average transaction amount per user and the top five states with the lowest average transaction amount per user. Display the results

import pandas as pd

file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# Load dataset
df = pd.read_excel(file_path, sheet_name="State_Txn and Users")

# Calculate total transaction amount by state
total_amount = df.groupby("State")["Amount (INR)"].sum()

# Identify latest year and quarter
latest_year = df["Year"].max()
latest_quarter = df.loc[
    df["Year"] == latest_year, "Quarter"
].max()

# Get registered users for the latest quarter
latest_users = df[
    (df["Year"] == latest_year) &
    (df["Quarter"] == latest_quarter)
].set_index("State")["Registered Users"]

# Combine results
state_summary = pd.DataFrame({
    "Total_Transaction_Amount": total_amount,
    "Registered_Users": latest_users
}).dropna()

# Calculate average transaction amount per user
state_summary["Average_Amount_Per_User"] = (
    state_summary["Total_Transaction_Amount"] /
    state_summary["Registered_Users"]
)

# Top five states
top_five = state_summary.nlargest(
    5, "Average_Amount_Per_User"
)

# Bottom five states
bottom_five = state_summary.nsmallest(
    5, "Average_Amount_Per_User"
)

print("Top 5 States - Highest Average Transaction Amount per User")
display(top_five.round(2))

print("Top 5 States - Lowest Average Transaction Amount per User")
display(bottom_five.round(2))


# # Device Brand usage Ratio

# In[64]:


#Merge the State_DeviceData dataset with the State_Txn and users dataset.

import pandas as pd

file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# Load datasets
device_df = pd.read_excel(
    file_path,
    sheet_name="State_DeviceData"
)

state_df = pd.read_excel(
    file_path,
    sheet_name="State_Txn and Users"
)

# Merge datasets using State, Year, and Quarter
merged_df = pd.merge(
    device_df,
    state_df,
    on=["State", "Year", "Quarter"],
    how="inner"
)

# Display first 10 rows
display(merged_df.head(10))

# Display dataset information
print("Merged Dataset Shape:", merged_df.shape)
print("\nColumn Names:")
print(merged_df.columns.tolist())


# In[66]:


#Calculate the ratio of users using each device brand to the total number of registered users in each state. Display the results in a tabular format.

import pandas as pd

# Load datasets
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"
device_df = pd.read_excel(file_path, sheet_name="State_DeviceData")
state_df = pd.read_excel(file_path, sheet_name="State_Txn and Users")

# Merge datasets
merged_df = pd.merge(
    device_df,
    state_df,
    on=["State", "Year", "Quarter"],
    how="inner"
)

# Rename suffixed columns for clarity
merged_df = merged_df.rename(columns={
    "Registered Users_x": "Brand_Registered_Users",
    "Registered Users_y": "Total_State_Registered_Users"
})

# Calculate device-user ratio relative to total state registered users
merged_df["User Ratio"] = merged_df["Brand_Registered_Users"] / merged_df["Total_State_Registered_Users"]
merged_df["User Ratio (%)"] = merged_df["User Ratio"] * 100

# Display results in tabular format
result_df = merged_df[[
    "State",
    "Year",
    "Quarter",
    "Brand",
    "Brand_Registered_Users",
    "Total_State_Registered_Users",
    "User Ratio",
    "User Ratio (%)"
]].copy()

display(result_df.head(20))


# In[68]:


#Create a bar chart depicting the device brand usage ratio for each state

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# Load datasets
device_df = pd.read_excel(file_path, sheet_name="State_DeviceData")
state_df = pd.read_excel(file_path, sheet_name="State_Txn and Users")

# Merge datasets
merged_df = pd.merge(
    device_df,
    state_df,
    on=["State", "Year", "Quarter"],
    how="inner"
)

# Calculate device users and usage ratio using the suffixed columns
merged_df["Device Users"] = merged_df["Registered Users_x"]
merged_df["Usage Ratio (%)"] = (
    merged_df["Device Users"] / merged_df["Registered Users_y"]
) * 100

# Aggregate average usage ratio by state and device brand
chart_df = (
    merged_df.groupby(["State", "Brand"])["Usage Ratio (%)"]
    .mean()
    .reset_index()
)

# Create grouped bar chart
plt.figure(figsize=(18, 8))

sns.barplot(
    data=chart_df,
    x="State",
    y="Usage Ratio (%)",
    hue="Brand"
)

plt.title("Device Brand Usage Ratio Across States")
plt.xlabel("State")
plt.ylabel("Device Usage Ratio (%)")
plt.xticks(rotation=90)
plt.legend(title="Device Brand", bbox_to_anchor=(1.02, 1), loc="upper left")
plt.tight_layout()
plt.show()


# # Data Visualization

# # Plot the total transactions and amount over time for a selected state

# In[69]:


#Create a line plot showing the total number of transactions and the total transaction amount over time, years and quarters for a selected state

import pandas as pd
import matplotlib.pyplot as plt

file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# Load state transaction dataset
df = pd.read_excel(file_path, sheet_name="State_Txn and Users")

# Select a state
selected_state = "Maharashtra"

# Filter data for selected state
state_df = df[df["State"] == selected_state].copy()

# Sort data chronologically
state_df = state_df.sort_values(["Year", "Quarter"])

# Create year-quarter labels
state_df["Period"] = (
    state_df["Year"].astype(str) + " Q" +
    state_df["Quarter"].astype(str)
)

# Plot total transactions over time
plt.figure(figsize=(12, 5))
plt.plot(
    state_df["Period"],
    state_df["Transactions"],
    marker="o"
)
plt.title(f"Total Transactions Over Time - {selected_state}")
plt.xlabel("Year and Quarter")
plt.ylabel("Total Transactions")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

# Plot total transaction amount over time
plt.figure(figsize=(12, 5))
plt.plot(
    state_df["Period"],
    state_df["Amount (INR)"],
    marker="o"
)
plt.title(f"Total Transaction Amount Over Time - {selected_state}")
plt.xlabel("Year and Quarter")
plt.ylabel("Transaction Amount (INR)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()


# # Create a pie chart showing the distribution of transaction types for a specific quarter

# In[72]:


#Create a pie chart showing the distribution of different transaction types for a selected state and quarters

import pandas as pd
import matplotlib.pyplot as plt

# Load the state transaction split dataset
file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"
df = pd.read_excel(file_path, sheet_name="State_TxnSplit")

# Select state, year, and quarter (change as needed)
selected_state = "Maharashtra"
selected_year = df["Year"].max()
selected_quarter = df[df["Year"] == selected_year]["Quarter"].max()

# Filter and aggregate by Transaction Type
filtered_df = df[
    (df["State"] == selected_state)
    & (df["Year"] == selected_year)
    & (df["Quarter"] == selected_quarter)
]

txn_by_type = (
    filtered_df.groupby("Transaction Type")["Transactions"]
    .sum()
    .sort_values(ascending=False)
)

# Plot pie chart
plt.figure(figsize=(9, 9))
plt.pie(
    txn_by_type.values,
    labels=txn_by_type.index,
    autopct="%1.1f%%",
    startangle=140,
)
plt.title(
    f"Transaction Type Distribution - {selected_state} (Q{selected_quarter} {selected_year})"
)
plt.tight_layout()
plt.show()



# # Visualize the population density of district in a selected state

# In[75]:


#Create a bar plot showing the population density of districts in a selected state.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# Load district demographics dataset
df = pd.read_excel(file_path, sheet_name="District Demographics")

# Select state (change as needed)
selected_state = "Maharashtra"

# Filter and sort districts by Density in descending order
state_df = (
    df[df["State"] == selected_state]
    .sort_values(by="Density", ascending=False)
)

# Create bar plot
plt.figure(figsize=(14, 6))
sns.barplot(
    data=state_df,
    x="District",
    y="Density",
    palette="viridis"
)

plt.title(f"Population Density of Districts in {selected_state}")
plt.xlabel("District")
plt.ylabel("Population Density (people per sq km)")
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()


# # Insights and Conclusions

# # Identify any trends or patterns in the transaction data

# In[76]:


#Analyze the transaction data to identify any noticeable trends or patterns. Summarize the findings.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# Load dataset
df = pd.read_excel(file_path, sheet_name="State_Txn and Users")

# Aggregate transactions and amount by year and quarter
trend_df = (
    df.groupby(["Year", "Quarter"])
    .agg({
        "Transactions": "sum",
        "Amount (INR)": "sum"
    })
    .reset_index()
)

# Create year-quarter column
trend_df["Period"] = (
    trend_df["Year"].astype(str) +
    " Q" +
    trend_df["Quarter"].astype(str)
)

trend_df = trend_df.sort_values(["Year", "Quarter"])

# Plot total transactions
plt.figure(figsize=(14, 6))
sns.lineplot(
    data=trend_df,
    x="Period",
    y="Transactions",
    marker="o"
)

plt.title("Quarterly Transaction Volume Trend")
plt.xlabel("Year and Quarter")
plt.ylabel("Total Transactions")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

# Plot total transaction amount
plt.figure(figsize=(14, 6))
sns.lineplot(
    data=trend_df,
    x="Period",
    y="Amount (INR)",
    marker="o"
)

plt.title("Quarterly Transaction Amount Trend")
plt.xlabel("Year and Quarter")
plt.ylabel("Total Transaction Amount (INR)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

# Display summary table
display(trend_df)


# In[ ]:


### Transaction Data Analysis – Key Findings

The quarterly transaction analysis of PhonePe data from 2018 to 2021 helps identify patterns in digital payment adoption and transaction activity.

- **Growth trend:** The analysis helps evaluate the growth in transaction volume over the observed quarters.
- **Transaction value:** Quarterly transaction amounts provide insights into changes in the overall value of digital payments.
- **Quarterly variations:** Differences between quarters highlight fluctuations in payment activity.
- **Pandemic period:** The 2020 data can be examined to understand changes in digital payment behavior during COVID-19.
- **Digital payment adoption:** The overall trend helps assess the expansion of PhonePe usage over time.

**Conclusion:** Quarterly transaction volume and transaction value are useful indicators for understanding digital payment growth, user behavior, and changes in payment activity across India.


# # Correlate demographic data with transaction data

# In[78]:


#Find the correlations between demographic data, example population density and transaction data, example transaction volume. Summarize your findings
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

file_path = "phonepe-pulse_raw-data_q12018-to-q22021-v0-1-5-1720351752.xlsx"

# Load datasets
transaction_df = pd.read_excel(file_path, sheet_name="District_Txn and Users")
demographics_df = pd.read_excel(file_path, sheet_name="District Demographics")

# Merge datasets
merged_df = pd.merge(
    transaction_df,
    demographics_df,
    on=["State", "District"],
    how="inner"
)

# Aggregate total transactions by district while keeping Density
district_df = merged_df.groupby(["State", "District"], as_index=False).agg({
    "Transactions": "sum",
    "Density": "first"
})

# Create regression scatter plot
plt.figure(figsize=(10, 6))
sns.regplot(
    data=district_df,
    x="Density",
    y="Transactions",
    scatter_kws={"alpha": 0.6}
)

plt.title("Population Density vs Transaction Volume")
plt.xlabel("Population Density")
plt.ylabel("Total Transaction Volume")
plt.grid(True)
plt.tight_layout()
plt.show()




# In[ ]:


### Correlation Analysis – Demographics vs Transactions

The objective of this analysis is to understand the relationship between district-level population density and PhonePe transaction volume.

The demographic dataset was merged with the district transaction dataset using State and District as common columns. Transaction volumes were aggregated at the district level, and Pearson correlation was used to measure the relationship.

**Key observations:**
- Population density helps examine whether densely populated districts have higher transaction activity.
- A positive correlation indicates that districts with higher population density tend to have higher transaction volumes.
- A negative correlation indicates that higher population density is associated with lower transaction volumes.
- A correlation close to zero suggests that population density alone does not explain transaction volume.

**Conclusion:** Population density is one demographic factor that may influence digital payment activity. However, transaction volume can also depend on registered users, income levels, internet access, and digital payment adoption.


# # Summarize finding and insights

# In[79]:


#Summarize the key findings and insights from your analysis. Provide actionable recommendations based on the data. Hint: type and print your recommendation and finding in the notebook

# Key Findings
findings = [
    "1. Transaction Trends: Analyze quarterly transaction volume and "
    "transaction amount to identify digital payment growth.",

    "2. State-wise Performance: Identify states with the highest and "
    "lowest average transaction values.",

    "3. Device Usage: Compare device brand usage ratios across states "
    "to understand customer device preferences.",

    "4. Demographic Analysis: Examine the relationship between "
    "population density and transaction volume.",

    "5. User Adoption: Compare registered users and transaction activity "
    "to identify states with growth opportunities.",

    "6. Transaction Categories: Analyze transaction types to identify "
    "the most frequently used PhonePe services."
]

# Business Recommendations
recommendations = [
    "1. Focus on low-performing states: Introduce targeted campaigns "
    "and digital payment awareness programs.",

    "2. Improve customer acquisition: Encourage new registrations "
    "in districts with lower user penetration.",

    "3. Optimize device experience: Improve app performance and "
    "compatibility for popular device brands.",

    "4. Target high-potential districts: Use demographic insights "
    "to identify areas for expanding digital payment adoption.",

    "5. Promote popular transaction categories: Improve the user "
    "experience and offer relevant promotions for frequently used services.",

    "6. Monitor quarterly performance: Track transaction volume, "
    "transaction value and registered users to identify growth "
    "opportunities and unusual changes."
]

print("=" * 65)
print("          PHONEPE PULSE - KEY FINDINGS")
print("=" * 65)

for finding in findings:
    print("\n" + finding)

print("\n" + "=" * 65)
print("          BUSINESS RECOMMENDATIONS")
print("=" * 65)

for recommendation in recommendations:
    print("\n" + recommendation)

print("\n" + "=" * 65)
print("                 FINAL CONCLUSION")
print("=" * 65)

print("""
The analysis of PhonePe Pulse data provides insights into transaction
trends, state-wise performance, device preferences, user adoption and
demographic patterns.

PhonePe can use these insights to improve customer engagement,
strengthen digital payment adoption, identify growth opportunities
and make data-driven business decisions.
""")


# In[ ]:




