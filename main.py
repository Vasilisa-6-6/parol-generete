import random

tex = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

parol = ''
print("Какой длины вы хотите пароль?")
a = int(input())

for _ in range(a):
    t = random.choice(tex)
    parol += t
print('Ваш пароль: '+ parol)