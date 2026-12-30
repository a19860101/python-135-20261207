from datetime import datetime

now = datetime.now()
date = now.strftime('%Y-%m-%d %H:%M:%S')

item = input('請輸入消費項目：')
price = input('請輸入消費金額：')

with open('money.txt','a',encoding='utf-8')as f:
    f.write(f'{date}\n{item}::{price}元 \n')

print('消費紀錄已儲存!!')