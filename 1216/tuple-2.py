#count()
# t1 = (1,2,5,9,1,6,2,4,3,3,5,4)
# print(t1.count(2))

# index()
# week = ('Sun','Mon','Tue','Wed','Thur','Fri','Sat')
# print(week.index('日'))

# a = ('apple', 'banana')
# b = ('dog', 'cat', 'monkey')

# c = a + b
# print(c)
# a = list(a)
# a.append('orange')
# a = tuple(a)

# print(a)

# unpacking
coord = (23,121)
# print(coord)
# print(coord[0])
# print(coord[1])
lat, lon = coord
print(lat)
print(lon)

resolution = (1920, 1080, '10bit')
width, height, deep = resolution
print(width)
print(height)