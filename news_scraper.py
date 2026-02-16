
import requests
from bs4 import BeautifulSoup

def scrape_headlines(url, output_file='headlines.txt'):
    """
    Scrape headlines from a news website and save to a text file.
    
    Args:
        url (str): The URL of the news website to scrape
        output_file (str): The name of the output file (default: headlines.txt)
    
    Returns:
        list: List of scraped headlines
    """
    
    try:
        # Set up headers with User-Agent to mimic a browser request
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        # Send GET request to fetch the HTML content
        print(f"Fetching data from: {url}")
        response = requests.get(url, headers=headers, timeout=10)
        
        # Check if request was successful (status code 200)
        if response.status_code == 200:
            print(f"✓ Successfully fetched data (Status Code: {response.status_code})")
        else:
            print(f"✗ Failed to fetch data (Status Code: {response.status_code})")
            return []
        
        # Parse HTML content using BeautifulSoup
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Find all headline tags (h2 tags - common for news headlines)
        # You can modify this based on the website structure
        headlines_tags = soup.find_all('h2')
        
        # Extract text from headline tags
        headlines = []
        for tag in headlines_tags:
            headline_text = tag.text.strip()
            if headline_text:  # Only add non-empty headlines
                headlines.append(headline_text)
        
        # Save headlines to text file
        if headlines:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write("=" * 60 + "\n")
                f.write("NEWS HEADLINES\n")
                f.write(f"Source: {url}\n")
                f.write("=" * 60 + "\n\n")
                
                for idx, headline in enumerate(headlines, 1):
                    f.write(f"{idx}. {headline}\n\n")
            
            print(f"✓ Successfully scraped {len(headlines)} headlines")
            print(f"✓ Headlines saved to: {output_file}")
        else:
            print("✗ No headlines found on the page")
        
        return headlines
    
    except requests.exceptions.Timeout:
        print("✗ Error: Request timed out")
        return []
    
    except requests.exceptions.ConnectionError:
        print("✗ Error: Failed to connect to the website")
        return []
    
    except requests.exceptions.RequestException as e:
        print(f"✗ Error making request: {e}")
        return []
    
    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")
        return []


def main():
    """
    Main function to run the web scraper
    """
    
    # BBC News (example)
    url = "https://www.bbc.com/news"
    
    print("=" * 60)
    print("WEB SCRAPER FOR NEWS HEADLINES")
    print("=" * 60)
    print()
    
    # Run the scraper
    headlines = scrape_headlines(url, output_file='headlines.txt')
    
    # Display first 5 headlines in console
    if headlines:
        print("\n--- Preview of scraped headlines ---")
        for idx, headline in enumerate(headlines[:5], 1):
            print(f"{idx}. {headline}")
        
        if len(headlines) > 5:
            print(f"\n... and {len(headlines) - 5} more headlines")
    
    print("\n" + "=" * 60)
    print("Scraping completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()
