Automated E-commerce Price Tracker

## Preview
![Project Demo output](demo.png)
![Project Demo Discord](demo1.png)

A lightweight, efficient Python-based automation tool that monitors product pricing and sends real-time alerts to Discord when criteria are met.
Features

    Automated Scraping: Uses requests and BeautifulSoup to parse live web data.

    Data Processing: Cleans raw HTML text into usable numeric data for logic-based filtering.

    Instant Alerts: Integrates with Discord Webhooks for real-time notifications.

Prerequisites

Ensure you have Python installed, then install the necessary dependencies:
Bash

pip install requests beautifulsoup4

Setup Instructions

    Clone this repository or copy market_tracker.py to your local machine.

    Open market_tracker.py and replace WEBHOOK_URL with your unique Discord Webhook URL.

    Run the script:
    Bash

    python market_tracker.py

Portfolio Notes

    Tech Stack: Python, Requests, BeautifulSoup4.

    Use Case: This script can be scaled to monitor any e-commerce site for price drops, inventory changes, or competitive analysis.
