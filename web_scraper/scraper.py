import requests
from bs4 import BeautifulSoup

def scrape_wikipedia_article(url):
    """
    Scrapes the main content of a Wikipedia article.

    Args:
        url: The URL of the Wikipedia article.

    Returns:
        A tuple containing the article title and the first few paragraphs of the article.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes

        soup = BeautifulSoup(response.content, 'html.parser')

        # The main content of a Wikipedia article is usually within a div with id="content"
        content_div = soup.find(id='content')

        # The title is usually the first h1 element within the content div
        title = content_div.find('h1', id='firstHeading').text

        # The main content paragraphs are typically <p> tags directly within the content area.
        # We'll grab the first 3 paragraphs for this example.
        paragraphs = content_div.find_all('p', limit=3)
        article_text = '\n'.join([p.text for p in paragraphs])

        return title, article_text

    except requests.exceptions.RequestException as e:
        return f"Error fetching the URL: {e}", ""
    except Exception as e:
        return f"An error occurred: {e}", ""

if __name__ == '__main__':
    # Example usage:
    # Scraping the Wikipedia page for "Web scraping"
    wikipedia_url = 'https://en.wikipedia.org/wiki/Web_scraping'
    article_title, article_content = scrape_wikipedia_article(wikipedia_url)

    if article_title:
        print(f"Title: {article_title}")
        print("\nFirst few paragraphs:")
        print(article_content)
