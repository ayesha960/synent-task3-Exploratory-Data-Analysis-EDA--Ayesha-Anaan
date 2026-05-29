# Netflix Dataset - Exploratory Data Analysis

# Import Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("netflix_titles.csv")

# BASIC INFORMATION

print("\nFirst 5 Rows in Dataset:\n")
print(df.head())

print("\nShape of Dataset:")
print(df.shape)

print("\nColumn Names in Dataset:")
print(df.columns)

print("\nMissing Values:")
print(df.isnull().sum())

# DATA CLEANING

# Filling missing values
df['country'] = df['country'].fillna('Unknown')
df['rating'] = df['rating'].fillna('Not Rated')

# SUMMARY STATISTICS

print("\nSummary Statistics:\n")
print(df.describe(include='all'))

# 1. MOVIES VS TV SHOWS

plt.figure(figsize=(6,5))
sns.countplot(x='type', data=df)
plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Content Type")
plt.ylabel("Count")
plt.show()

# 2. CONTENT RELEASE TREND
plt.figure(figsize=(12,6))
release_year = df['release_year'].value_counts().sort_index()
release_year.plot()
plt.title("Netflix Content Release Trend")
plt.xlabel("Year")
plt.ylabel("Number of Releases")
plt.show()

# 3. TOP 10 COUNTRIES

top_countries = df['country'].value_counts().head(10)
plt.figure(figsize=(10,6))
top_countries.plot(kind='bar')
plt.title("Top 10 Countries Producing Netflix Content")
plt.xlabel("Country")
plt.ylabel("Number of Titles")
plt.show()

# 4. MOST COMMON RATINGS
plt.figure(figsize=(10,5))
sns.countplot(
    y='rating',
    data=df,
    order=df['rating'].value_counts().index
)
plt.title("Distribution of Content Ratings")
plt.show()

# 5. CORRELATION ANALYSIS
# Select numeric columns
numeric_cols = df.select_dtypes(include=['int64', 'float64'])

# Correlation Matrix
correlation = numeric_cols.corr()
plt.figure(figsize=(6,4))
sns.heatmap(
    correlation,
    annot=True
)
plt.title("Correlation Heatmap")
plt.show()

