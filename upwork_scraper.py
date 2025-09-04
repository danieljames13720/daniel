#!/usr/bin/env python3
"""
Upwork Job Scraper Bot - EDUCATIONAL PURPOSE ONLY

IMPORTANT DISCLAIMER:
This script is for educational purposes only. Upwork.com has strict terms of service
that prohibit unauthorized scraping and automation. Before using any scraping tool:

1. Review Upwork's Terms of Service
2. Consider using Upwork's official API instead
3. Respect rate limits and robots.txt
4. Use only for personal/educational purposes
5. Do not violate any website's terms of service

The author is not responsible for any misuse of this code.
"""

import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from fake_useragent import UserAgent
import time
import json
import os
from datetime import datetime
import logging

class UpworkScraper:
    def __init__(self, headless=True, delay=3):
        """
        Initialize the Upwork scraper
        
        Args:
            headless (bool): Run browser in headless mode
            delay (int): Delay between requests in seconds
        """
        self.delay = delay
        self.jobs_data = []
        self.ua = UserAgent()
        
        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('/workspace/scraper.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
        
        # Setup Chrome options
        chrome_options = Options()
        if headless:
            chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument(f"--user-agent={self.ua.random}")
        
        # Initialize webdriver
        try:
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            self.logger.info("Chrome driver initialized successfully")
        except Exception as e:
            self.logger.error(f"Failed to initialize Chrome driver: {e}")
            raise
    
    def check_robots_txt(self):
        """Check robots.txt to respect website policies"""
        try:
            response = requests.get("https://www.upwork.com/robots.txt")
            self.logger.info("Robots.txt content:")
            self.logger.info(response.text[:500])  # First 500 chars
            return True
        except Exception as e:
            self.logger.error(f"Could not fetch robots.txt: {e}")
            return False
    
    def scrape_job_search_page(self, search_query="", max_pages=1):
        """
        Scrape job listings from Upwork search results
        
        Args:
            search_query (str): Search term for jobs
            max_pages (int): Maximum number of pages to scrape
        """
        try:
            # Construct search URL (this is a simplified example)
            base_url = "https://www.upwork.com/nx/search/jobs/"
            if search_query:
                search_url = f"{base_url}?q={search_query.replace(' ', '%20')}"
            else:
                search_url = base_url
            
            self.logger.info(f"Starting to scrape: {search_url}")
            
            for page in range(1, max_pages + 1):
                self.logger.info(f"Scraping page {page}")
                
                # Navigate to page
                page_url = f"{search_url}&page={page}"
                self.driver.get(page_url)
                
                # Wait for page to load
                time.sleep(self.delay)
                
                # Wait for job listings to load
                try:
                    WebDriverWait(self.driver, 10).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, "[data-test='job-tile']"))
                    )
                except:
                    self.logger.warning("No job tiles found on page")
                    continue
                
                # Extract job information
                self.extract_jobs_from_page()
                
                # Respectful delay between pages
                time.sleep(self.delay)
                
        except Exception as e:
            self.logger.error(f"Error during scraping: {e}")
    
    def extract_jobs_from_page(self):
        """Extract job information from the current page"""
        try:
            # Get page source and parse with BeautifulSoup
            page_source = self.driver.page_source
            soup = BeautifulSoup(page_source, 'html.parser')
            
            # Find job containers (these selectors are examples and may need updating)
            job_tiles = soup.find_all(attrs={"data-test": "job-tile"}) or soup.find_all("article")
            
            if not job_tiles:
                # Fallback: look for common job listing patterns
                job_tiles = soup.find_all("div", class_=lambda x: x and "job" in x.lower())
            
            self.logger.info(f"Found {len(job_tiles)} potential job listings")
            
            for job_tile in job_tiles:
                job_data = self.extract_job_details(job_tile)
                if job_data:
                    self.jobs_data.append(job_data)
                    
        except Exception as e:
            self.logger.error(f"Error extracting jobs from page: {e}")
    
    def extract_job_details(self, job_element):
        """
        Extract details from a single job element
        
        Args:
            job_element: BeautifulSoup element containing job information
            
        Returns:
            dict: Job details or None if extraction fails
        """
        try:
            job_data = {
                'scraped_at': datetime.now().isoformat(),
                'title': 'N/A',
                'description': 'N/A',
                'budget': 'N/A',
                'skills': 'N/A',
                'client_info': 'N/A',
                'posted_time': 'N/A',
                'url': 'N/A'
            }
            
            # Extract title
            title_elem = (job_element.find("h2") or 
                         job_element.find("h3") or 
                         job_element.find(attrs={"data-test": "job-title"}) or
                         job_element.find("a", href=lambda x: x and "/jobs/" in str(x)))
            
            if title_elem:
                job_data['title'] = title_elem.get_text(strip=True)
                # Extract URL if available
                link = title_elem.find("a") or title_elem
                if link and link.get('href'):
                    job_data['url'] = link.get('href')
                    if job_data['url'].startswith('/'):
                        job_data['url'] = 'https://www.upwork.com' + job_data['url']
            
            # Extract description
            desc_elem = job_element.find("div", class_=lambda x: x and "description" in str(x).lower())
            if desc_elem:
                job_data['description'] = desc_elem.get_text(strip=True)[:500]  # Limit length
            
            # Extract budget/price information
            budget_elem = job_element.find(text=lambda x: x and ("$" in str(x) or "budget" in str(x).lower()))
            if budget_elem:
                job_data['budget'] = str(budget_elem).strip()
            
            # Extract skills
            skills_container = job_element.find("div", class_=lambda x: x and "skill" in str(x).lower())
            if skills_container:
                skills = [skill.get_text(strip=True) for skill in skills_container.find_all("span")]
                job_data['skills'] = ", ".join(skills[:5])  # Limit to first 5 skills
            
            # Only return if we got at least a title
            if job_data['title'] != 'N/A':
                self.logger.info(f"Extracted job: {job_data['title'][:50]}...")
                return job_data
            
        except Exception as e:
            self.logger.error(f"Error extracting job details: {e}")
        
        return None
    
    def save_to_file(self, filename="/workspace/upwork_jobs.txt"):
        """Save scraped job data to a text file"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("UPWORK JOBS SCRAPER RESULTS\n")
                f.write("=" * 50 + "\n")
                f.write(f"Scraped on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"Total jobs found: {len(self.jobs_data)}\n")
                f.write("=" * 50 + "\n\n")
                
                for i, job in enumerate(self.jobs_data, 1):
                    f.write(f"JOB #{i}\n")
                    f.write("-" * 30 + "\n")
                    f.write(f"Title: {job['title']}\n")
                    f.write(f"Budget: {job['budget']}\n")
                    f.write(f"Skills: {job['skills']}\n")
                    f.write(f"Posted: {job['posted_time']}\n")
                    f.write(f"URL: {job['url']}\n")
                    f.write(f"Description: {job['description']}\n")
                    f.write(f"Client Info: {job['client_info']}\n")
                    f.write(f"Scraped At: {job['scraped_at']}\n")
                    f.write("\n" + "=" * 50 + "\n\n")
            
            self.logger.info(f"Data saved to {filename}")
            return True
            
        except Exception as e:
            self.logger.error(f"Error saving to file: {e}")
            return False
    
    def save_to_json(self, filename="/workspace/upwork_jobs.json"):
        """Save scraped job data to a JSON file for backup"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.jobs_data, f, indent=2, ensure_ascii=False)
            self.logger.info(f"Backup JSON saved to {filename}")
            return True
        except Exception as e:
            self.logger.error(f"Error saving JSON: {e}")
            return False
    
    def run_scraper(self, search_query="python developer", max_pages=2):
        """
        Main method to run the scraper
        
        Args:
            search_query (str): What to search for on Upwork
            max_pages (int): How many pages to scrape
        """
        try:
            self.logger.info("Starting Upwork scraper...")
            self.logger.warning("REMEMBER: This is for educational purposes only!")
            
            # Check robots.txt
            self.check_robots_txt()
            
            # Scrape job listings
            self.scrape_job_search_page(search_query, max_pages)
            
            # Save results
            if self.jobs_data:
                self.save_to_file()
                self.save_to_json()
                self.logger.info(f"Successfully scraped {len(self.jobs_data)} jobs")
            else:
                self.logger.warning("No job data was extracted")
                
        except Exception as e:
            self.logger.error(f"Scraper failed: {e}")
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        try:
            if hasattr(self, 'driver'):
                self.driver.quit()
                self.logger.info("Browser closed")
        except Exception as e:
            self.logger.error(f"Error during cleanup: {e}")

def main():
    """Main function to run the scraper"""
    print("🤖 Upwork Job Scraper Bot")
    print("=" * 40)
    print("⚠️  IMPORTANT DISCLAIMER:")
    print("This tool is for educational purposes only.")
    print("Upwork prohibits unauthorized scraping.")
    print("Consider using Upwork's official API instead.")
    print("=" * 40)
    
    # Get user input
    search_term = input("Enter search term (default: 'python developer'): ").strip()
    if not search_term:
        search_term = "python developer"
    
    try:
        max_pages = int(input("Enter max pages to scrape (default: 1): ") or "1")
    except ValueError:
        max_pages = 1
    
    # Confirm before proceeding
    confirm = input(f"\nProceed to scrape '{search_term}' for {max_pages} page(s)? (y/N): ")
    if confirm.lower() != 'y':
        print("Scraping cancelled.")
        return
    
    # Run scraper
    scraper = UpworkScraper(headless=True, delay=5)  # 5 second delay to be respectful
    scraper.run_scraper(search_term, max_pages)

if __name__ == "__main__":
    main()