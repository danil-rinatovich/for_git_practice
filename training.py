import requests

# response = requests.get(
#     'https://wttr.in/Moscow', params={'format': 'j1'}
# )
#
# data = response.json()
#
# for hour in data['weather'][0]['hourly']:
#     time = ('0' + str(int(hour['time']) // 100))[-2:]
#
#     print(
#         f'{time}:00 — '
#         f'{hour['tempC']}°C, '
#         f'дождь {hour['chanceofrain']}%'
#     )

response = requests.get(
    'https://wttr.in/Moscow', params={'format': 'j1'}
)

data = response.json()
print(data['weather'])

