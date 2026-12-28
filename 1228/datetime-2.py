from datetime import datetime, date

# print(datetime.now())
# print(datetime.today())
# print(date.today())

# import random
# print(random.__all__)

# import datetime
# print(datetime.__all__)

now = datetime.now()
# print(now.year)
# print(now.month)
# print(now.day)
# print(now.hour)
# print(now.minute)
# print(now.second)
# print(now.microsecond)

# 年分
# print(now.strftime('%Y'))
# print(now.strftime('%y'))

# 月份
# print(now.strftime('%m'))
# print(now.strftime('%B'))
# print(now.strftime('%b'))

# 日期
# print(now.strftime('%d'))

# 時
# print(now.strftime('%H'))
# print(now.strftime('%I'))

# 分
# print(now.strftime('%M'))

# 秒
# print(now.strftime('%S'))

# AMPM
# print(now.strftime('%p'))

# 星期
# print(now.strftime('%A'))
# print(now.strftime('%a'))
# print(now.strftime('%w'))

# 一年的第幾周
# print(now.strftime('%W'))


print(now.strftime('%Y-%m-%d %H:%M:%S'))
print(now.strftime('%Y-%m-%d %p %I:%M:%S '))




