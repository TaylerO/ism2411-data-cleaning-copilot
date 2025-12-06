#Purpose:
#Import Needed Libraries
#In order to access Panda resources like data frames
import pandas as pd

#Load Raw File
#In order to access the uncleaned data
raw_file = "data/raw/sales_data_raw.csv"
df = pd.read_csv(raw_file)

#Cleaning Process
#1 Standardize Column Names
#This makes everything more readable, clean, and applicable
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

#Removing Whitespace
#Cleans up data and prevents unwanted errors
df['prodname'] = df['prodname'].str.strip()
df['category'] = df['category'].str.strip()

#Handling Missing Prices and Quantities
#These missing values can bring up errors and alter completeness of the data
df = df.dropna(subset = ['price', 'qty'])

#Remove Rows with Invalid Values
#Invalid data negatively impacts caluclations and clarity
df['price'] = pd.to_numeric(df['price'], errors = 'coerce')
df['qty'] = pd.to_numeric(df['qty'], errors = 'coerce')

#Cleaned Data File
#Good to store raw and cleaned data separately for comaparison
processed_file = "data/processed/sales_data_clean.csv"
df.to_csv(processed_file, index = False)

#Create a function that that loads the data from a given file path.
def load_data(raw_file):
    return pd.read_csv(raw_file)

#Create a function that takes in a DataFrame and returns the DataFrame with standardized column names and removes whitespace.
def clean_column_names(df):
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].str.strip()
    return df

#Create a function that handles the missing Nan values in a given dataframe.
def handle_missing_values(df):
    df = df.dropna(subset=['price', 'qty'])
    return df

#Create a function that takes in a DataFrame and removes invalid rows.
def remove_invalid_rows(df):
    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    df['qty'] = pd.to_numeric(df['qty'], errors='coerce')
    df = df.dropna(subset=['price', 'qty'])
    df = df[(df['price'] >= 0) & (df['qty'] >= 0)]
    return df

if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)
    df_clean.to_csv(cleaned_path, index=False)
    print("Cleaning complete. First few rows:")
    print(df_clean.head())