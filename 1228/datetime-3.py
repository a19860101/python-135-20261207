from datetime import datetime, timedelta

now = datetime.now()

print(datetime.now() + timedelta(days = 3))
print(now + timedelta(hours = 3))
print(now - timedelta(days = 30))