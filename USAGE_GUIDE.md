# Upwork Scraper Bot - Usage Guide

## 🚨 Important Legal Notice

**This project is for educational purposes only.** Upwork.com has strict terms of service that prohibit unauthorized scraping and automation. Using this tool on Upwork may result in:

- Account suspension or termination
- IP address blocking
- Legal consequences

**Always respect website terms of service and consider official APIs first.**

## 📋 What This Project Includes

### 1. Educational Scraper (`upwork_scraper.py`)
- Demonstrates web scraping techniques
- Shows proper error handling and logging
- Includes respectful delays and user-agent rotation
- **WARNING**: Will likely be blocked by Upwork's anti-bot measures

### 2. Demo Scraper (`demo_scraper.py`)
- Creates sample job data to show output format
- Safe to run without violating any terms of service
- Shows what scraped data would look like

### 3. Test Scripts
- `test_scraper.py` - Tests basic functionality
- `run_scraper.py` - Simple runner script

## 🚀 How to Use

### Option 1: Run Demo (Recommended)
```bash
# Activate virtual environment
source venv/bin/activate

# Run safe demo
python demo_scraper.py
```

### Option 2: Educational Test (May be blocked)
```bash
# Activate virtual environment
source venv/bin/activate

# Run educational test (will likely be blocked)
python test_scraper.py
```

### Option 3: Interactive Mode
```bash
# Activate virtual environment
source venv/bin/activate

# Run interactive scraper
python upwork_scraper.py
```

## 📄 Output Files

The scraper creates several output files:

### 1. Text File (`*_jobs.txt`)
Human-readable format with job details:
```
JOB #1
------------------------------
Title: Python Developer - Web Applications
Budget: $30-50/hour
Skills: Python, Django, Flask, PostgreSQL
Posted: 2 hours ago
URL: https://example.com/job/python-developer-1
Description: We are looking for an experienced Python developer...
Client Info: Verified client, 4.9 rating, 50+ jobs posted
Scraped At: 2024-01-15T10:30:00
```

### 2. JSON File (`*_jobs.json`)
Machine-readable format for further processing:
```json
{
  "metadata": {
    "generated_at": "2024-01-15T10:30:00",
    "total_jobs": 5
  },
  "jobs": [
    {
      "title": "Python Developer - Web Applications",
      "budget": "$30-50/hour",
      "skills": "Python, Django, Flask, PostgreSQL",
      "description": "We are looking for...",
      "url": "https://example.com/job/python-developer-1"
    }
  ]
}
```

### 3. Log File (`scraper.log`)
Detailed activity log for debugging:
```
2024-01-15 10:30:00,123 - INFO - Starting scraper...
2024-01-15 10:30:01,456 - INFO - Chrome driver initialized
2024-01-15 10:30:02,789 - WARNING - No job tiles found
```

## ⚙️ Configuration

You can customize the scraper behavior:

```python
from upwork_scraper import UpworkScraper

# Create scraper with custom settings
scraper = UpworkScraper(
    headless=True,      # Run browser in background
    delay=5             # Wait 5 seconds between requests
)

# Run with custom parameters
scraper.run_scraper(
    search_query="python developer",  # What to search for
    max_pages=2                      # How many pages to scrape
)
```

## 🛡️ Ethical Guidelines

### DO:
- ✅ Use for educational purposes only
- ✅ Respect robots.txt files
- ✅ Include delays between requests
- ✅ Use proper user agents
- ✅ Check terms of service first
- ✅ Consider official APIs

### DON'T:
- ❌ Scrape without permission
- ❌ Overload servers with requests
- ❌ Ignore rate limits
- ❌ Violate terms of service
- ❌ Use for commercial purposes without permission
- ❌ Scrape personal/private data

## 🔧 Troubleshooting

### Chrome Driver Issues
```bash
# Update Chrome
sudo apt update && sudo apt upgrade google-chrome-stable

# Clear webdriver cache
rm -rf ~/.wdm
```

### Permission Errors
```bash
# Fix file permissions
chmod +x upwork_scraper.py
chmod +x demo_scraper.py
```

### Virtual Environment Issues
```bash
# Recreate virtual environment
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 🎯 Alternatives to Scraping

Instead of scraping, consider:

1. **Official APIs**: Check if the website offers an API
2. **RSS Feeds**: Many job sites provide RSS feeds
3. **Manual Collection**: Sometimes manual data collection is more appropriate
4. **Third-party Services**: Use legitimate job aggregation services
5. **Partnerships**: Contact the website directly for data access

## 📞 Support

This is an educational project. For production use cases:
- Use official APIs when available
- Consult legal advice for compliance
- Consider professional web scraping services
- Respect website terms of service

## 📝 License

This project is for educational purposes only. The author is not responsible for any misuse of this code. Always comply with applicable laws and terms of service.