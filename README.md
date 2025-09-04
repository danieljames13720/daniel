# Upwork Job Scraper Bot

An educational web scraping bot that demonstrates how to extract job listings from Upwork.com and save them to text files.

## ⚠️ Important Disclaimer

**This project is for educational purposes only.** Upwork.com has strict terms of service that prohibit unauthorized scraping and automation. Before using any scraping tool:

1. ✅ Review Upwork's Terms of Service
2. ✅ Consider using Upwork's official API instead
3. ✅ Respect rate limits and robots.txt
4. ✅ Use only for personal/educational purposes
5. ✅ Do not violate any website's terms of service

**The author is not responsible for any misuse of this code.**

## Features

- 🤖 Automated job listing extraction
- 📝 Save results to .txt and .json files
- 🛡️ Respectful scraping with delays
- 📊 Comprehensive logging
- 🎯 Customizable search queries
- 🔧 Selenium-based for dynamic content

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. The script will automatically download ChromeDriver when first run.

## Usage

### Basic Usage
```bash
python upwork_scraper.py
```

### Quick Test
```bash
python run_scraper.py
```

### Programmatic Usage
```python
from upwork_scraper import UpworkScraper

# Initialize scraper
scraper = UpworkScraper(headless=True, delay=5)

# Run scraper
scraper.run_scraper(search_query="python developer", max_pages=1)
```

## Output Files

- `upwork_jobs.txt` - Human-readable job listings
- `upwork_jobs.json` - Machine-readable backup
- `scraper.log` - Detailed logging information

## Configuration

The scraper can be configured with:
- `headless`: Run browser in headless mode (default: True)
- `delay`: Delay between requests in seconds (default: 3)
- `search_query`: What to search for
- `max_pages`: Maximum pages to scrape

## Ethical Considerations

This tool is designed to be educational and respectful:
- ✅ Includes appropriate delays between requests
- ✅ Respects robots.txt
- ✅ Uses random user agents
- ✅ Comprehensive logging
- ✅ Clear disclaimers about terms of service

## Legal Notice

Web scraping may violate terms of service. Always:
1. Check the website's robots.txt
2. Review terms of service
3. Consider official APIs
4. Use responsibly and ethically

## Dependencies

- `requests` - HTTP requests
- `beautifulsoup4` - HTML parsing
- `selenium` - Browser automation
- `webdriver-manager` - ChromeDriver management
- `fake-useragent` - Random user agents

## Support

This is an educational project. For production use cases, consider:
- Upwork's official API
- Authorized data access methods
- Professional web scraping services

---

**Remember: Always respect website terms of service and use automation responsibly.**