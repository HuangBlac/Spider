import requests
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}
resp = requests.get('https://www.sohu.com/', headers=headers)
print(resp.status_code)
if resp.status_code == 200:
    print(resp.text)