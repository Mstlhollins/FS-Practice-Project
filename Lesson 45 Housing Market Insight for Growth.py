#Import the necessary libraries and load the dataset into Pandas DataFrame
import pandas as pd
import numpy as np


df=pd.read_csv("HousePrices.csv")




#Perform basic data exploration and data cleaning if necessary

print(df.head())

print(df.shape)

print(df.info())

print(df.describe(include='all'))

print(df.isnull().sum())

print(f"Duplicates: {df.duplicated().sum()}")

#Calculate the average house price using .mean()
average_price = df['price'].mean()
print(f"Average House Price: ${average_price:,.2f}")

#Find the most common number of bedrooms and bathrooms
most_common_beds = df['bedrooms'].mode()[0]
most_common_baths = df['bathrooms'].mode()[0]

#Identify any correlation between the house price and other numeric features (e.g., sqft_living, waterfront, and view) using .corr() functions

price_corr = corr_matrix['price'].sort_values(ascending=False)
print(price_corr)


#Calculate the average price of waterfront and non-waterfront houses

average_prices = df.groupby("waterfront")["price"].mean()

#Determine the average price of houses with different numbers of floors

avg_price_by_floors = df.groupby('floors')['price'].mean()

print(avg_price_by_floors)

#Analyze the average price based on the house condition
analysis=df.groupby('condition')['price'].agg(
    count='count',
    average_price='mean',
    median_price='median',
    std_dev='std'
).reset_index()
print(analysis)

