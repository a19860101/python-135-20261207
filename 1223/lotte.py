import random


# lotte = random.sample(range(1,50),k=6)
# lotte.sort()
# print('你的號碼為')
# for n in lotte:
#     print(f'{n}',end=','
num = int(input('請選擇要開的次數：'))
x = 1
for i in range(num):
    lotte = random.sample(range(1,50),k=6)
    lotte.sort()
    print(f'第{x}組:', end='')
    for n in lotte:
        print(f'{n}',end=',')
    print()
    x += 1
