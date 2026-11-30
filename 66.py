import numpy as np
from numba import njit
from math import isqrt


# @njit
def test():
    best_x = 0
    # best_d = 0
    # dict = {}
    for d in range(0,1000):
        not_found = True
        if np.sqrt(d) != int(np.sqrt(d)):
            y = 1
            while not_found:
                y += 1
                # x = np.sqrt(1+d*(y**2))
                n = 1 + d * y **2
                if not (n%16) in [0,1,4,9]: continue
                x = isqrt(n)
                if x*x == n:
                    if x>best_x:
                        best_x = x
                        best_d = d
                        print(x,d)
                        print(x*x - d*y*y) 
                    break
                # y += 1c
    print(best_x, best_d)
                
    
        



test()
    








# best_x = 0
# best_d = 0 
# for d in range(0,1000):
#     if np.sqrt(d) != int(np.sqrt(d)):
#         mini = int(np.sqrt(d*best_x**2))
#         for y in range(mini,10000):
#             x = np.sqrt(1+d*(y**2))
#             # print(x,y)
#             if x == int(x) and x > best_x:
#                 best_x = int(x)
#                 best_d = int(d)
#                 print(f"best d is {best_d} with x as {best_x}")

            

            
            
            # print(best_d)
# print(f"best d is {best_d} with x as {best_x}")
