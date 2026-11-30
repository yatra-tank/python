import math # importing a module, module: math
print(math.sqrt(25))
print(math.factorial(5))
print(math.pi)

import math as m # importing with alias
print(m.sqrt(36))
print(m.factorial(4))

from math import sqrt # importing specific functions
print(sqrt(49))

from math import sqrt, factorial, pi # importing multiple functions
print(sqrt(64))
print(factorial(5))
print(pi)

import random # module: random
sequence = ["cat", "dog", "bear"]
print(random.choice(sequence))

import statistics # module: satistics
marks = [70, 80, 90, 100]
print(statistics.mean(marks))
print(statistics.median(marks))

import datetime # module: datetime
today = datetime.datetime.now().day
# today = datetime.date.today()
print(today)

import calendar # module: calender
print(calendar.month(2026, 11))