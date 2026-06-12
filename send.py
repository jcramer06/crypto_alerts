import smtplib
import alerts
from dotenv import load_dotenv
import os

load_dotenv()

email = os.getenv('EMAIL')
password = os.getenv('APP_PASSWORD')

smtpObj = smtplib.SMTP('smtp.gmail.com', 587)
smtpObj.starttls()
smtpObj.login(email, password)



def sendAlert(name, percent):
    from_address = email
    to_address = email
    if percent > 0:
        message = "Subject:"+ name +" Alert\n\n" + name + " is up " + str(percent) + "%"
    else:
        message = "Subject:"+ name +" Alert\n\n" + name + " is down " + str(percent) + "%"
    smtpObj.sendmail(from_address, to_address, message)

def find_volatility(request):
    formatted = request["data"]
    for i in formatted:
        change = i['quote']['USD']['percent_change_1h']
        if abs(change) > 3:
            sendAlert(i["name"], change)

request = alerts.api_request()
find_volatility(request)

smtpObj.quit()