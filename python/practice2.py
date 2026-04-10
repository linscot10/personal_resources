# import math 

# def hypotenuse(leg1: float, leg2: float):
#     side = leg1**2 + leg2**2
#     print(side)
#     hypo=math.sqrt(side)
#     return hypo
# if  __name__=="__main__":
#     print(hypotenuse(3,4))
#     print(hypotenuse(5,12)) # 13.0
#     print(hypotenuse(1,1))

import random 


# for i in range(7):
#     print("The result of the throw:",random.randint(1,40))
# words = ["atlas", "banana", "carrot"]
# random.shuffle(words)
# print(words)
# print(random.choice(words))

from random import randint, seed

# seed(1337)
# this will always produce the same "random" number
print(dir(random))