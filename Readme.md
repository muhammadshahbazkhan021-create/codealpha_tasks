# CodeAlpha - Web Scraping, EDA & Data Visualization Project

## Project Overview

This project was completed as part of the Data Analytics Internship at CodeAlpha.

The project combines three tasks:

1. Web Scraping
2. Exploratory Data Analysis (EDA)
3. Data Visualization

Data was collected by scraping the Books to Scrape website and then analyzed to discover patterns, trends, and insights.

---

## Objectives

* Collect data from a public website using Python.
* Create a custom dataset.
* Perform data cleaning and exploratory data analysis.
* Generate meaningful visualizations.
* Extract insights from the collected data.

---

## Dataset Information

Source: Books to Scrape

Collected Fields:

* Title
* Price
* Rating
* Availability

Total Records: Approximately 1000 Books

---

## Technologies Used

* Python
* Requests
* BeautifulSoup
* Pandas
* Matplotlib
* Seaborn

---

## Project Structure

CodeAlpha_WebScraping_Books/

├── web_scraping.py

├── books_dataset.csv

├── eda_books.ipynb

├── visualization_books.ipynb

├── README.md

└── requirements.txt

---

## Task 1: Web Scraping

The website was scraped using Requests and BeautifulSoup.

Steps Performed:

* Accessed multiple pages of the website.
* Extracted book information.
* Stored data in a structured format.
* Exported the collected data to a CSV file.

Output:

books_dataset.csv

---

## Task 2: Exploratory Data Analysis (EDA)

Analysis Performed:

* Dataset overview
* Data types inspection
* Missing value detection
* Duplicate record checking
* Price analysis
* Rating distribution analysis

Key Questions:

* What is the average book price?
* Which book is the most expensive?
* Which rating occurs most frequently?
* Are there any missing values?

---

## Task 3: Data Visualization

Visualizations Created:

* Rating Distribution
* Price Distribution
* Average Price by Rating
* Top 10 Most Expensive Books

These visualizations help identify patterns and trends within the dataset.

---

## Key Insights

* Most books have medium ratings.
* Book prices vary significantly.
* Highly rated books are not always the most expensive.
* The dataset contains a wide range of book categories and prices.

---

## How to Run the Project

### Install Dependencies

pip install -r requirements.txt

### Run Web Scraper

python web_scraping.py

### Open Analysis Notebooks

eda_books.ipynb

visualization_books.ipynb

---

## Internship Information

Project completed for the Data Analytics Internship Program at CodeAlpha.

---

## Author

Muhammad Shahbaz Khan

Data Analytics Intern
