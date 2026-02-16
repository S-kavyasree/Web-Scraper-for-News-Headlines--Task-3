# Web Scraper for News Headlines – Python Application

A simple and efficient web scraper built using Python that automatically extracts top headlines from news websites and saves them to a text file. This application helps users stay updated with the latest news through automated data collection.

---

## 📌 Features

* **Automated web scraping** from news websites
* **HTTP GET requests** using the `requests` library
* **HTML parsing** with BeautifulSoup4
* **User-Agent header** to mimic browser requests
* **Error handling** with try-except blocks for robust operation
* **Status code validation** (200, 404, 500, etc.)
* **Text file export** of all scraped headlines
* **Clean console output** with progress indicators
* **Customizable target URLs** for different news sources
* **Timeout handling** to prevent hanging requests

---

## 🛠️ Technologies Used

* **Python 3.x**
* **requests** – For making HTTP requests
* **BeautifulSoup4** – For parsing HTML content
* **JSON** – For potential data structuring

---

## 📸 Screenshots

### Terminal Output
Shows the scraper running successfully with status code confirmation and headline count.

### Scraped Headlines
Displays the `headlines.txt` file containing real-time news headlines from BBC News.


## 🚀 Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/news-scraper.git
cd news-scraper
```

### 2. Install Required Packages
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install requests beautifulsoup4
```

### 3. Run the Application
```bash
python news_scraper.py
```

---

## 📁 Project Structure

```
news-scraper/
├── news_scraper.py          # Main application file
├── headlines.txt            # Output file with scraped headlines
├── requirements.txt         # Python dependencies
├── screenshots/             # Application screenshots
│   ├── terminal_output.png
│   ├── headlines_output.png
│   └── project_files.png
└── README.md               # Project documentation
```

---

## 💡 How It Works

1. **Sends HTTP GET request** to the target news website
2. **Validates response** using HTTP status codes
3. **Parses HTML content** using BeautifulSoup
4. **Extracts headlines** from `<h2>` tags (customizable)
5. **Saves to text file** with proper formatting
6. **Displays preview** in the console

---

## ⚙️ Customization

### Change Target Website
Open `news_scraper.py` and modify the URL:

```python
url = "https://www.bbc.com/news"  # Change to your preferred news site
```

### Change HTML Tags to Scrape
Modify the tag selector:

```python
headlines_tags = soup.find_all('h2')  # Change 'h2' to 'h3', 'div', etc.
```

### Change Output File Name
```python
scrape_headlines(url, output_file='my_headlines.txt')
```

---

## 📚 Key Concepts Covered

### ✅ HTTP Requests
- **GET requests** for fetching web content
- **Headers** and User-Agent configuration
- **Timeout handling** for network reliability

### ✅ Web Scraping
- **HTML parsing** with BeautifulSoup
- **Tag extraction** (find, find_all methods)
- **Text extraction** from HTML elements

### ✅ Error Handling
- **Try-except blocks** for graceful error management
- **Connection errors** handling
- **Timeout exceptions** handling

### ✅ File Operations
- **Writing to text files** with UTF-8 encoding
- **Formatted output** with headers and numbering

---

## 👤 Author

S kavya sree  
Python Developer Intern  
Task 3: Web Scraper for News Headlines  
Submission Date: 16/02/2026

---

