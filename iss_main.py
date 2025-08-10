import requests
from datetime import datetime
import smtplib
import os
import time

sender="yusufkoraycan@gmail.com"
to_addrs="yusufkoraycan@gmail.com"
password=os.getenv("PASSWORD")


MY_LAT = 37.000000 # Adana latitude
MY_LONG = 35.321335 # Adana longitude


response = requests.get(url="http://api.open-notify.org/iss-now.json")
response.raise_for_status()
data = response.json()
print(data)

iss_latitude = float(data["iss_position"]["latitude"])
iss_longitude = float(data["iss_position"]["longitude"])

#Your position is within +5 or -5 degrees of the ISS position.


parameters = {
    "lat": MY_LAT,
    "lng": MY_LONG,
    "formatted": 0,
}

response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
response.raise_for_status()
data = response.json()
sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

time_now = datetime.now()
hour = time_now.hour


def send_mail():
    with smtplib.SMTP("smtp.gmail.com",587) as connection:
        connection.starttls()
        connection.login(user=sender,password=password)
        connection.sendmail(from_addr=sender,to_addrs=to_addrs,msg="Look up!")


while True:
    time.sleep(60)
    if hour > sunset or hour <=sunrise:
        if abs(MY_LAT-iss_latitude <=5) and (abs(MY_LONG-iss_longitude <= 5)):
            send_mail()
    else:
        print("Not send any email.")
