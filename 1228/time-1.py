import time

# 時間戳 1970-1-1 00:00:00
# print(time.time())
#
# print(time.ctime())
#
# print(time.localtime())
#
# print(time.gmtime())

now = time.localtime()
print(now)
print(now.tm_year)
print(now.tm_mon)
print(now.tm_mday)
print(now.tm_hour)
print(now.tm_min)
print(now.tm_sec)
print(now.tm_yday)
print(now.tm_wday)