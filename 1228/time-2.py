import time
count = int(input('請輸入倒數的秒數：'))

for i in range(count, 0, -1):
    print(i)
    time.sleep(1)

print('時間到!')