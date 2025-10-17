# Hopentia - Dementia Patient Safety System

**Hopentia** is a Python-based safety application designed to assist dementia patients and their caregivers.  
It helps track patient locations, store safe zones, and send automatic alerts via Telegram when a patient leaves a safe area or presses a “Lost Alert” button.



##  Project Overview

Hopentia provides a simple and effective user interface using **Kivy**, enabling:
- Manual location entry
- Storing and viewing previous locations
- Defining and monitoring safety zones
- Sending real-time alerts to caregivers via **Telegram API**
- Continuous background monitoring of the patient’s location

This system aims to offer peace of mind to caregivers and independence to patients.



##  Features

-  **Save Location** — Manually save current or named locations  
-  **Show Last Location** — Display the most recently saved location  
-  **Show All Locations** — Scrollable view of all stored locations  
-  **Lost Alert** — Sends an emergency alert via Telegram  
-  **Monitor Safety Zones** — Checks if the patient is in a predefined safe zone  
-  **Background Monitoring** — Automatically tracks location at intervals  



##  Technologies Used
 Programming Language- Python 
 GUI Framework- Kivy 
 Database - SQLite 
 API-Telegram Bot API 
 Modules - `threading`, `time`, `database.py`, `location_services.py`, `telegram_alerts.py` 



##  File Structure

project-folder/
mainui.py # Main UI app (Hopentia)
database.py # Handles saving, fetching, and retrieving safety zones
location_services.py # Fetches the current location 
telegram_alerts.py # Sends alerts using Telegram API
pycache/ # Auto-generated cache files (ignore)
README.md # Project description file

