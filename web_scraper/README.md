# Python Web Scraper for Wikipedia

This project contains a simple Python script to scrape the main content of a Wikipedia article.

## Setup

1.  **Create a virtual environment (recommended):**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

2.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

To run the scraper, execute the `scraper.py` script:

```bash
python3 scraper.py
```

By default, it scrapes the Wikipedia page for "Web scraping". You can change the URL in the `if __name__ == '__main__':` block in `scraper.py` to scrape a different Wikipedia article.
