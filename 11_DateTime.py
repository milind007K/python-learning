import datetime     #datetime module in Python is used to work with dates, time, time differences, and time zones. It is very useful for programs that deal with time, scheduling, logging, etc.
import pytz         #work with time zone


#1. Working with Dates
d = datetime.date(2016 , 7 , 15)
print(d)

tday = datetime.date.today()
print(tday)
print(tday.isoweekday())

#2.timedelta is used to add or subtract time.
tdelta = datetime.timedelta(days=89)
print(tday + tdelta)

#3.Working with Date and Time Together
now = datetime.now()
print(now)

#4. Formatting Date and Time
now = datetime.now()

print(now.strftime("%d-%m-%Y"))
print(now.strftime("%H:%M:%S"))

#5.Time Zones
tz = pytz.timezone("Asia/Kolkata")

time = datetime.now(tz)

print(time)

print(datetime.now(pytz.timezone("US/Eastern")))
print(datetime.now(pytz.timezone("Europe/London")))
print(datetime.now(pytz.timezone("Asia/Tokyo")))