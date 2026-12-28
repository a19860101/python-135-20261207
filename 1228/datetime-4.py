from datetime import datetime,date

birth_txt = input('請輸入出生年月日（YYYY-MM-DD）：')
# year = input('請輸入年分')
# month = input('請輸入月分')
# day = input('請輸入日')
# result = f'{year}-{month}-{day}'
birth = datetime.strptime(birth_txt,'%Y-%m-%d').date()
# print(birth)
today = date.today()
# print(today)
age = today.year - birth.year

print(age)