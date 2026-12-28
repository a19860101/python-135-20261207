from datetime import datetime

birth_txt = input('請輸入出生年月日（YYYY-MM-DD）：')
# year = input('請輸入年分')
# month = input('請輸入月分')
# date = input('請輸入日')
# result = f'{year}-{month}-{date}'
birth = datetime.strptime(birth_txt,'%Y-%m-%d')

print(birth)


