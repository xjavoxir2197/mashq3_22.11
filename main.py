import random
import string
import math

task21 = ''.join(random.choices(string.digits, k=6))
print(task21)

task22 = random.randint(1, 10)
print(math.factorial(task22))

sample_text = "abcdefghijklmnopqrstuvwxyz"
task23 = random.choice(sample_text)
print(task23)

task24 = random.randint(0, 50)
if task24 % 7 == 0:
    print("7 ga bo'linadi")
else:
    print("7 ga bo'linmaydi")

task25 = random.randint(1, 4)
if task25 == 1:
    print("bir")
elif task25 == 2:
    print("ikki")
elif task25 == 3:
    print("uch")
else:
    print("tort")
