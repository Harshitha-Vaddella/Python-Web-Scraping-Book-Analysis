# Python Web Scraping and Book Data Analysis

## Project Overview
This project uses Python web scraping to collect book information from [Books to Scrape](https://books.toscrape.com/). It extracts data from all 50 pages and performs data cleaning, analysis, validation, and visualization.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- Pandas
- Matplotlib

## Data Collected
The project collected information for 1,000 books, including:
- Book Title
- Price
- Availability
- Star Rating
- Product URL
- Category

## Project Features
- Scraped all 50 website pages.
- Extracted book details and categories.
- Cleaned book prices into numeric values.
- Exported the dataset to CSV.
- Analyzed average, minimum, and maximum prices.
- Compared book prices by category.
- Checked missing values and duplicate records.
- Created data visualizations.

## Project Files
- `main.py` – Main scraping and analysis code.
- `requirements.txt` – Required Python libraries.
- `books_all_pages_with_categories.csv` – Complete scraped dataset.
- `top_10_book_categories.png` – Category distribution chart.
- `book_price_distribution.png` – Price distribution chart.
- `book_rating_distribution.png` – Rating distribution chart.
- `average_price_by_category.png` – Average price by category chart.

## Dataset Summary
- Total Books: 1,000
- Total Categories: 50
- Missing Values: 0
- Duplicate Records: 0

  ```markdown
## Data Visualizations

### Top 10 Book Categories
![Top 10 Book Categories](top_10_book_categories.png)

### Book Price Distribution
![Book Price Distribution](book_price_distribution.png)

### Book Rating Distribution
![Book Rating Distribution](book_rating_distribution.png)

### Average Price by Category
![Average Price by Category](average_price_by_category.png)

## How to Run

1. Clone or download this repository.

2. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
```

3. Run the project:

```bash
python main.py
```

## Learning Outcomes
Practiced web scraping, HTML parsing, pagination, data extraction, data cleaning, exploratory data analysis, data validation, and visualization using Python.
