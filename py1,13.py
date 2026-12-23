import p13
print(p13.sub(10,20))
print(p13.add(10, 50))


# __ name __ == "__main__"
def test():
    print("Running file")

if __name__ == "__main__":
    test()

# 8 bulit-in Module example
import random
print(random.randint(1,10))

# 9 multiple Import example

import math
import random
print(math.sqrt(49))
print(random.randint(5,10))