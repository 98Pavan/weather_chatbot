import requests

url='https://api.open-meteo.com/v1/forecast?latitude=19.07&longitude=72.88&current=temperature_2m'

response=requests.get(url)


print("Status code:", response.status_code)
print("Data:", response.json())