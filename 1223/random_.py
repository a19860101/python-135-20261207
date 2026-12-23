import random

# print(random.random())
# print(random.randint(1,100))
# print(random.randrange(1,100,2))
# print(random.sample(m,k=2))

m = ['特獎','一獎','二獎','參加獎','銘謝惠顧']
# print(random.choice(m))

print(random.choices(m,k=3,weights=[1,3,5,20,71]))