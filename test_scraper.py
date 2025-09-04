#!/usr/bin/env python3
"""
Simple test script for the Upwork scraper
"""

import sys
sys.path.append('/workspace')

from upwork_scraper import UpworkScraper

def test_basic_functionality():
    """Test basic scraper functionality"""
    print("🧪 Testing Upwork Scraper...")
    print("=" * 40)
    
    try:
        # Create scraper instance
        scraper = UpworkScraper(headless=True, delay=2)
        
        # Test robots.txt check
        print("📋 Checking robots.txt...")
        scraper.check_robots_txt()
        
        # Test a very limited scrape (just 1 page, educational purpose)
        print("🔍 Testing basic scraping (1 page only)...")
        scraper.scrape_job_search_page(search_query="python", max_pages=1)
        
        # Save results
        if scraper.jobs_data:
            scraper.save_to_file("/workspace/test_results.txt")
            scraper.save_to_json("/workspace/test_results.json")
            print(f"✅ Test completed! Found {len(scraper.jobs_data)} job listings")
            
            # Show first job as sample
            if scraper.jobs_data:
                first_job = scraper.jobs_data[0]
                print("\n📄 Sample job listing:")
                print(f"Title: {first_job['title'][:100]}...")
                print(f"Budget: {first_job['budget']}")
                print(f"Skills: {first_job['skills'][:100]}...")
        else:
            print("⚠️  No job data extracted (this might be due to anti-bot measures)")
            
    except Exception as e:
        print(f"❌ Test failed: {e}")
        
    finally:
        # Clean up
        if 'scraper' in locals():
            scraper.cleanup()
        
    print("\n📁 Check the following files for results:")
    print("- test_results.txt (human-readable)")
    print("- test_results.json (machine-readable)")
    print("- scraper.log (detailed logs)")

if __name__ == "__main__":
    test_basic_functionality()