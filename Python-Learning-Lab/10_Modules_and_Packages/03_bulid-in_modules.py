# Bulid-in Modules

# Math Module
import math

print(math.sqrt(100))
print(math.factorial(5))
print(math.ceil(4.3))
print(math.floor(4.9))


# Random Module
import random

print(random.randint(1,10))

names = ["SanX","Arun","Kumar"]

print(random.choice(names))


# Date & Time Modules
from datetime import datetime

current_time = datetime.now()

print("Current Date and Time:",current_time)


# OS Modules
import os

print("Current Directory:",os.getcwd())
print("Filed:",os.listdir())