#!/usr/bin/env python3
"""
Simple runner script for the Upwork scraper
"""

from upwork_scraper import UpworkScraper

def run_quick_test():
    """Run a quick test of the scraper"""
    print("🧪 Running quick test...")
    
    # Initialize scraper with conservative settings
    scraper = UpworkScraper(headless=True, delay=5)
    
    # Run a small test
    scraper.run_scraper(search_query="web development", max_pages=1)
    
    print("✅ Test completed! Check upwork_jobs.txt for results.")

if __name__ == "__main__":
    run_quick_test()