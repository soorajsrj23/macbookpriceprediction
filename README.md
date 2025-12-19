📊 Used MacBook Price Analysis & Prediction (Kerala)
🔍 Project Overview

This project analyzes the used MacBook market in Kerala by scraping online listings, cleaning unstructured data, performing exploratory data analysis, building a Power BI dashboard, and developing a machine learning model to predict used MacBook prices.

The goal is to understand:

What factors affect used MacBook prices

Which models retain value better

How RAM, storage, and year influence prices

How data-driven insights can help buyers and sellers

🛠️ Tools & Technologies

Python (Pandas, NumPy, Regex)

Web Scraping (BeautifulSoup / Selenium)

Data Visualization (Matplotlib, Seaborn)

Power BI (Interactive Dashboard)

Machine Learning (Scikit-learn – Random Forest)

GitHub (Project hosting)

📁 Project Structure
Macbook-Used-Price-Analysis/
│
├── data/
│   ├── raw/
│   │   └── used_macbooks_raw.csv
│   ├── cleaned/
│   │   └── used_macbooks_cleaned.csv
│
├── notebooks/
│   ├── 01_scraper.ipynb
│   ├── 02_cleaning.ipynb
│   ├── 03_EDA.ipynb
│   └── 04_price_prediction.ipynb
│
├── scripts/
│   ├── scraper.py
│   └── cleaning.py
│
├── dashboard/
│   └── dashboard.pbix
│
├── results/
│   ├── charts/
│   └── model/
│       └── macbook_price_model.pkl
│
└── README.md

🧹 Data Collection & Cleaning

Scraped used MacBook listings from online marketplaces

Extracted information from unstructured text:

RAM

Storage

Model (Air / Pro / MacBook)

Manufacturing Year

Removed duplicates

Handled missing values using statistical methods

Standardized price format

📊 Exploratory Data Analysis (EDA)

Key insights from EDA:

MacBook Pro models have higher average resale value

Prices increase significantly with:

Higher RAM

Newer manufacturing year

Older models show higher price variance

RAM and Year are the strongest price indicators

Visuals created:

Price distribution

Price by model

RAM vs price scatter plot

Correlation heatmap

📈 Power BI Dashboard (Phase 4)

The Power BI dashboard provides an interactive view of the used MacBook market.

🔹 Dashboard Features

Card

Average Used MacBook Price

Bar Chart

Average Price by MacBook Model

Line Chart

Price Trend by Manufacturing Year

Scatter Plot

RAM vs Price (Size = Storage, Color = Model)

Slicers

Filter by Model, RAM, Year

Map (Optional)

Listings distribution by location

📌 This dashboard allows users to quickly identify pricing trends and value retention across models.

🤖 Machine Learning Model

A Random Forest Regressor was trained to predict used MacBook prices.

✅ Features Used

RAM

Storage

Manufacturing Year

✅ Evaluation Metrics

Mean Absolute Error (MAE)

Root Mean Squared Error (RMSE)

The trained model was saved as:

macbook_price_model.pkl

💡 Key Insights

RAM and manufacturing year contribute more to price than storage

MacBook Pro retains value better compared to other models

Prices show depreciation after a certain age threshold

Used Apple laptops maintain stronger resale value compared to most competitors

🎯 Business Applications

Helps buyers determine fair market price

Helps sellers price their MacBooks competitively

Can be extended to other regions or laptop brands

Useful for re📊 Used MacBook Price Analysis & Prediction (Kerala)
🔍 Project Overview

This project analyzes the used MacBook market in Kerala by scraping online listings, cleaning unstructured data, performing exploratory data analysis, building a Power BI dashboard, and developing a machine learning model to predict used MacBook prices.

The goal is to understand:

What factors affect used MacBook prices

Which models retain value better

How RAM, storage, and year influence prices

How data-driven insights can help buyers and sellers

🛠️ Tools & Technologies

Python (Pandas, NumPy, Regex)

Web Scraping (BeautifulSoup / Selenium)

Data Visualization (Matplotlib, Seaborn)

Power BI (Interactive Dashboard)

Machine Learning (Scikit-learn – Random Forest)

GitHub (Project hosting)

📁 Project Structure
Macbook-Used-Price-Analysis/
│
├── data/
│   ├── raw/
│   │   └── used_macbooks_raw.csv
│   ├── cleaned/
│   │   └── used_macbooks_cleaned.csv
│
├── notebooks/
│   ├── 01_scraper.ipynb
│   ├── 02_cleaning.ipynb
│   ├── 03_EDA.ipynb
│   └── 04_price_prediction.ipynb
│
├── scripts/
│   ├── scraper.py
│   └── cleaning.py
│
├── dashboard/
│   └── dashboard.pbix
│
├── results/
│   ├── charts/
│   └── model/
│       └── macbook_price_model.pkl
│
└── README.md

🧹 Data Collection & Cleaning

Scraped used MacBook listings from online marketplaces

Extracted information from unstructured text:

RAM

Storage

Model (Air / Pro / MacBook)

Manufacturing Year

Removed duplicates

Handled missing values using statistical methods

Standardized price format

📊 Exploratory Data Analysis (EDA)

Key insights from EDA:

MacBook Pro models have higher average resale value

Prices increase significantly with:

Higher RAM

Newer manufacturing year

Older models show higher price variance

RAM and Year are the strongest price indicators

Visuals created:

Price distribution

Price by model

RAM vs price scatter plot

Correlation heatmap

📈 Power BI Dashboard (Phase 4)

The Power BI dashboard provides an interactive view of the used MacBook market.

🔹 Dashboard Features

Card

Average Used MacBook Price

Bar Chart

Average Price by MacBook Model

Line Chart

Price Trend by Manufacturing Year

Scatter Plot

RAM vs Price (Size = Storage, Color = Model)

Slicers

Filter by Model, RAM, Year

Map (Optional)

Listings distribution by location

📌 This dashboard allows users to quickly identify pricing trends and value retention across models.

🤖 Machine Learning Model

A Random Forest Regressor was trained to predict used MacBook prices.

✅ Features Used

RAM

Storage

Manufacturing Year

✅ Evaluation Metrics

Mean Absolute Error (MAE)

Root Mean Squared Error (RMSE)

The trained model was saved as:

macbook_price_model.pkl

💡 Key Insights

RAM and manufacturing year contribute more to price than storage

MacBook Pro retains value better compared to other models

Prices show depreciation after a certain age threshold

Used Apple laptops maintain stronger resale value compared to most competitors

🎯 Business Applications

Helps buyers determine fair market price

Helps sellers price their MacBooks competitively

Can be extended to other regions or laptop brands

Useful for resale platforms and refurbishers

🚀 Future Enhancements

Add more listings for improved model accuracy

Include condition and battery health data

Deploy the model as a web application

Automate daily data updates

👤 Author

Sooraj MT
Aspiring Data Analyst

🔗 LinkedIn: (https://www.linkedin.com/in/sooraj-mt/)sale platforms and refurbishers

🚀 Future Enhancements

Add more listings for improved model accuracy

Include condition and battery health data

Deploy the model as a web application

Automate daily data updates

👤 Author

Your Name
Aspiring Data Analyst
📍 India / UAE
🔗 LinkedIn: (Add your LinkedIn profile link)