import requests
apikey="4O6UJMSNCYJPZ72N"


# replace the "demo" apikey below with your own key from https://www.alphavantage.co/support/#api-key
url = 'https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY&symbol=IBM&interval=5min&apikey=demo'
r = requests.get(url)
data = r.json()

n='Meta Data'
m=data['Meta Data']

print(data[n],'\n')
print(m)

