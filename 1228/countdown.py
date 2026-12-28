import time
from datetime import datetime

# target = input('請輸入目標日期：')
target = '2027-12-25'
target = datetime.strptime(target, '%Y-%m-%d')

while True:
    now = datetime.now()
    remaining = target - now

    if remaining.total_seconds() <= 0:
        print('時間到')
        break
    print(remaining)

    time.sleep(1)