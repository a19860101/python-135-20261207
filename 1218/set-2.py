coffee = {'小美','阿強','大華'}
milktea = {'阿強','大華','小珍','小名'}
water = {'小名','小珍','大華'}

# 集合運算
# 聯集
# print(coffee.union(milktea))
print(coffee | milktea)
# 交集
# print(coffee.intersection(milktea))
# print(coffee.intersection(milktea.intersection(water)))
print(coffee & milktea)
# 差集
# print(coffee.difference(milktea))
# print(milktea.difference(coffee))
print(milktea - coffee)
print(coffee - milktea)
# 對稱差集
# print(coffee.symmetric_difference(milktea))
print(milktea ^ coffee)


# 只喝咖啡
# print(coffee.difference(milktea.union(water)))

# 喝咖啡也喝奶茶但不喝水的人
print((coffee & milktea) - water)

# 只喝水
print(water - (coffee | milktea))

