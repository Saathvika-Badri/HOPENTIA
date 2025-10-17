import database
import telegram_alerts
import time

def get_current_location():
    """
    Fetches the latest saved location from the database.
    """
    current_location = database.get_last_location()  # Fetch from database

    if not current_location:
        print(" ERROR: No location data available!")
        return None

    return current_location.strip().lower()  # Normalize for comparison

def check_safety_zone():
    """
    Checks if the latest location is within the safety zones.
    Sends an alert if outside.
    """
    current_location = get_current_location()

    if not current_location:
        print(" ERROR: No valid current location retrieved.")
        return

    # Fetch stored safety zones and normalize them
    safety_zones = [zone.strip().lower() for zone in database.get_safety_zones()]

    print(f"DEBUG: Safety Zones -> {safety_zones}")  # Debugging
    print(f"DEBUG: Checking location -> {current_location}")  # Debugging

    if current_location not in safety_zones:
        alert_message = f" Alert! Patient has stepped out of safety zones! Current Location: {current_location}"
        print(alert_message)  # Debugging
        telegram_alerts.send_telegram_alert(alert_message)
    else:
        print(" Safe Zone Detected: No alert needed.")  # Debugging

def start_gps():
    """
    Runs a loop to check location every 10 seconds.
    """
    try:
        while True:
            check_safety_zone()
            time.sleep(10)
    except KeyboardInterrupt:
        print(" GPS monitoring stopped.")
