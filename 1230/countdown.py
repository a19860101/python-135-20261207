import time
from datetime import datetime

target = input('請輸入目標日期：')
# target = '2027-01-01'
target = datetime.strptime(target, '%Y-%m-%d')

while True:
    now = datetime.now()
    remaining = target - now

    if remaining.total_seconds() <= 0:
        print('時間到')
        break
    days = remaining.days
    seconds = remaining.seconds

    hours = seconds // 3600
    minute = seconds % 3600 // 60
    sec = seconds % 60

    print(f'還有{days}天{hours}小時{minute}分{sec}秒')

    time.sleep(1)