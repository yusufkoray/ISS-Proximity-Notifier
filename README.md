## ISS Proximity Notifier

This Python program tracks the current position of the International Space Station (ISS) relative to a specified location (default is Adana, Turkey) and sends an email notification when the ISS is within ±5 degrees latitude and longitude of that location during nighttime hours.

The program fetches real-time ISS coordinates from an open API, checks if the ISS is close to the user's location within a defined threshold, and determines if it is currently night by using sunrise and sunset times obtained from another API. If both conditions are met, it sends an email alert via Gmail SMTP.

To use the program, you need to install the `requests` library and set your Gmail password as an environment variable named `PASSWORD`. The program runs in a continuous loop, checking the ISS position every 60 seconds.

## Usage:

1. Install dependencies:

```
pip install requests
```

2. Set your Gmail app password in your environment variables:

```
export PASSWORD='your_gmail_app_password'
```

3. Adjust the latitude (`MY_LAT`) and longitude (`MY_LONG`) in the script to your location if desired.

4. Run the script:

```
python iss_notifier.py
```

## Important notes:

- Gmail requires you to use an app password or enable access for less secure apps to send emails via SMTP.  
- The script uses local system time to determine night hours.  
- The program continuously runs and checks every minute, so ensure your machine stays powered on.  
- Make sure your internet connection is active for API requests.

This script is a simple but practical tool to get notified when the ISS is visible overhead during nighttime near your location.
