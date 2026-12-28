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

# print(now.strftime('%Y'))
# print(now.strftime('%y'))
#
# print(now.strftime('%m'))
# print(now.strftime('%B'))
# print(now.strftime('%b'))
#
# print(now.strftime('%d'))
#
# print(now.strftime('%H'))
# print(now.strftime('%I'))
#
# print(now.strftime('%M'))
#
# print(now.strftime('%S'))
#
# print(now.strftime('%p'))
#
# print(now.strftime('%A'))
# print(now.strftime('%a'))
#
# print(now.strftime('%w'))
#
# print(now.strftime('%W'))


print(now.strftime('%Y-%m-%d %H:%M:%S'))
print(now.strftime('%Y-%m-%d %p %I:%M:%S '))




