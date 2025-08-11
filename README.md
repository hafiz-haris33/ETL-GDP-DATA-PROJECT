# Extract, Transform, and Load GDP Data

## 📌 Project Overview

This project is a **hands-on ETL (Extract, Transform, Load) pipeline** created in Python as part of the *IBM Python Project for Data Engineering* course on Coursera. It automatically retrieves GDP data for all countries from an archived IMF/Wikipedia page, processes it, and stores it in both CSV and SQLite database formats.

The pipeline also filters countries with GDP greater than **100 billion USD** and logs all operations with timestamps.

---

## 🎯 Project Scenario

You are a **Junior Data Engineer** tasked with building a reusable ETL process for a global firm to keep GDP data updated for market analysis. The data source is updated twice yearly, so the pipeline ensures the firm can refresh data effortlessly.

---

## 🔹 Data Source

**URL:** [Archived Wikipedia GDP Data](https://web.archive.org/web/20230902185326/https://en.wikipedia.org/wiki/List_of_countries_by_GDP_%28nominal%29)

* Original GDP values: **Million USD**
* Converted to: **Billion USD** (rounded to 2 decimal places)

---

## 📂 Files Generated

* **Countries\_by\_GDP.csv** → Country and GDP data
* **World\_Economies.db** → SQLite DB with table `Countries_by_GDP`
* **etl\_project\_log.txt** → Logs of ETL steps with timestamps

---

## 🛠️ Technologies & Libraries Used

* Python
* BeautifulSoup
* Requests
* SQLite3
* Pandas
* Logging

---

## 🔄 ETL Pipeline Steps

1. **Extract** → Fetch and parse HTML to get country names and GDP values.
2. **Transform** → Convert GDP from millions to billions, round to 2 decimal places.
3. **Load** → Save to CSV and SQLite database.
4. **Query** → Display countries with GDP > 100 billion USD.
5. **Log** → Record every step with timestamps.

---

## 📊 Example Output

| Country       | GDP\_USD\_billion |
| ------------- | ----------------- |
| United States | 26854.60          |
| China         | 17963.17          |
| Japan         | 4231.14           |
| Germany       | 4072.19           |
| ...           | ...               |

---

## 🚀 How to Run

```bash
pip install requests beautifulsoup4 pandas numpy
python etl_project_gdp.py
```

**Check outputs:** CSV file, SQLite DB, and log file in the project folder.

---

## 📌 Key Features

* Automated ETL pipeline
* Web scraping from IMF/Wikipedia archive
* Data transformation (million → billion USD)
* CSV and SQLite storage
* Query execution & timestamped logging

---

## 📜 License

For **educational purposes** as part of IBM’s *Python Project for Data Engineering* course.
