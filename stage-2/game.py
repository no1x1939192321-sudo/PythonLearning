import random
result = False

var = input('Введите "орел" или "решка": ')
var = 1 if var == '' else var
cast = random.randint(a:0,b:1):
if var == cast:
    result = True
    print("Победа!")
else:
    result = False
    print("Поражение!")
