from datetime import datetime

while True:
    now = datetime.now()
    date = now.strftime('%Y-%m-%d %H:%M:%S')

    item = input('請輸入消費項目或輸入Q結束：')
    if item.upper() == 'Q':
        print('結束')
        break
    price = input('請輸入消費金額：')

    with open('money.txt','a',encoding='utf-8')as f:
        f.write(f'{date}\n{item}::{price}元 \n')
        f.write('-----------------------------------\n\n')

    print('消費紀錄已儲存!!')