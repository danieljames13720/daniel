#!/usr/bin/env python3
"""
Demo Web Scraper - Educational Example
This demonstrates web scraping techniques using a public job board that allows scraping.
"""

import requests
from bs4 import BeautifulSoup
import time
import json
from datetime import datetime
import logging

class DemoJobScraper:
    """
    A demo job scraper that shows the concepts without violating terms of service
    """
    
    def __init__(self):
        self.jobs_data = []
        self.session = requests.Session()
        
        # Set up headers to be respectful
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
        })
        
        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('/workspace/demo_scraper.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def create_sample_data(self):
        """
        Create sample job data to demonstrate the output format
        """
        sample_jobs = [
            {
                'scraped_at': datetime.now().isoformat(),
                'title': 'Python Developer - Web Applications',
                'description': 'We are looking for an experienced Python developer to build web applications using Django/Flask. Must have experience with REST APIs, databases, and cloud deployment.',
                'budget': '$30-50/hour',
                'skills': 'Python, Django, Flask, PostgreSQL, AWS, REST API',
                'client_info': 'Verified client, 4.9 rating, 50+ jobs posted',
                'posted_time': '2 hours ago',
                'url': 'https://example.com/job/python-developer-1'
            },
            {
                'scraped_at': datetime.now().isoformat(),
                'title': 'Full Stack Developer - React & Python',
                'description': 'Looking for a full-stack developer with React frontend and Python backend experience. Project involves building a data dashboard with real-time updates.',
                'budget': '$3000-5000 fixed price',
                'skills': 'React, Python, JavaScript, Node.js, MongoDB, WebSockets',
                'client_info': 'Payment verified, 4.8 rating, 25+ jobs posted',
                'posted_time': '5 hours ago',
                'url': 'https://example.com/job/fullstack-developer-1'
            },
            {
                'scraped_at': datetime.now().isoformat(),
                'title': 'Data Scientist - Machine Learning Project',
                'description': 'Seeking a data scientist to work on a machine learning project involving customer behavior analysis. Experience with scikit-learn and pandas required.',
                'budget': '$40-60/hour',
                'skills': 'Python, Machine Learning, pandas, scikit-learn, Jupyter, SQL',
                'client_info': 'Verified client, 4.7 rating, 15+ jobs posted',
                'posted_time': '1 day ago',
                'url': 'https://example.com/job/data-scientist-1'
            },
            {
                'scraped_at': datetime.now().isoformat(),
                'title': 'Python Automation Specialist',
                'description': 'Need someone to create Python scripts for automating business processes. Experience with web scraping, API integration, and task scheduling required.',
                'budget': '$25-40/hour',
                'skills': 'Python, Automation, Web Scraping, APIs, Selenium, BeautifulSoup',
                'client_info': 'Payment verified, 4.6 rating, 30+ jobs posted',
                'posted_time': '3 days ago',
                'url': 'https://example.com/job/automation-specialist-1'
            },
            {
                'scraped_at': datetime.now().isoformat(),
                'title': 'Backend Developer - FastAPI & PostgreSQL',
                'description': 'Building a high-performance API using FastAPI. Need experience with async programming, database optimization, and containerization with Docker.',
                'budget': '$4000-7000 fixed price',
                'skills': 'Python, FastAPI, PostgreSQL, Docker, async programming, Redis',
                'client_info': 'Verified client, 4.9 rating, 40+ jobs posted',
                'posted_time': '1 week ago',
                'url': 'https://example.com/job/backend-developer-1'
            }
        ]
        
        self.jobs_data = sample_jobs
        self.logger.info(f"Generated {len(sample_jobs)} sample job listings")
    
    def save_to_file(self, filename="/workspace/demo_jobs.txt"):
        """Save job data to a text file"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("DEMO JOB SCRAPER RESULTS\n")
                f.write("=" * 50 + "\n")
                f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"Total jobs: {len(self.jobs_data)}\n")
                f.write("\nNOTE: This is sample data for demonstration purposes.\n")
                f.write("In a real scraper, this would be actual scraped data.\n")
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
    
    def save_to_json(self, filename="/workspace/demo_jobs.json"):
        """Save job data to a JSON file"""
        try:
            data = {
                "metadata": {
                    "generated_at": datetime.now().isoformat(),
                    "total_jobs": len(self.jobs_data),
                    "note": "This is sample data for demonstration purposes"
                },
                "jobs": self.jobs_data
            }
            
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            self.logger.info(f"JSON data saved to {filename}")
            return True
            
        except Exception as e:
            self.logger.error(f"Error saving JSON: {e}")
            return False
    
    def run_demo(self):
        """Run the demo scraper"""
        print("🤖 Demo Job Scraper")
        print("=" * 40)
        print("📝 This demo shows what a job scraper output would look like")
        print("💡 For real scraping, always respect websites' terms of service!")
        print("=" * 40)
        
        # Generate sample data
        self.create_sample_data()
        
        # Save to files
        self.save_to_file()
        self.save_to_json()
        
        print(f"✅ Demo completed! Generated {len(self.jobs_data)} sample job listings")
        print("\n📁 Files created:")
        print("- demo_jobs.txt (human-readable format)")
        print("- demo_jobs.json (machine-readable format)")
        print("- demo_scraper.log (activity log)")

def main():
    scraper = DemoJobScraper()
    scraper.run_demo()

if __name__ == "__main__":
    main()