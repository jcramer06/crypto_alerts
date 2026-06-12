import json
import ssl
import urllib.parse
import urllib.request
import certifi
from dotenv import load_dotenv
import os
load_dotenv()

api_key = os.getenv('API_KEY')

def api_request():
    params = urllib.parse.urlencode(
        {
            "start": "1",
            "limit": "100",
            "convert": "USD",
        }
    )
    request = urllib.request.Request(
        f"https://pro-api.coinmarketcap.com/v1/cryptocurrency/listings/latest?{params}",
        headers={
            "Accept": "application/json",
            "X-CMC_PRO_API_KEY": api_key,
        },
    )
    context = ssl.create_default_context(cafile=certifi.where())
    with urllib.request.urlopen(request, context=context) as response:
        data = json.load(response)
        return data
