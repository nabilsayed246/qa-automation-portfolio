import requests

response=requests.get("https://httpbin.org/status/404")
try: 
    response.raise_for_status()
except requests.exceptions.RequestException:
    print("The API returned an HTTP error")


    
