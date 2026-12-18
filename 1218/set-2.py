coffee = {'小美','阿強','大華'}
milktea = {'阿強','大華','小珍','小名'}
water = {'小名','小珍','大華'}

# 集合運算
# 聯集
print(coffee.union(milktea))
# 交集
print(coffee.intersection(milktea))
# 差集
print(coffee.difference(milktea))
print(milktea.difference(coffee))
# 對稱差集
print(coffee.symmetric_difference(milktea))