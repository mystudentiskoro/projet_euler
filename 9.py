import numpy as np 
for i in range(1, int(1000)):
    for j in range(1,int(1000)-i+1):
        for k in range(1,int(1000)-i-j+1):
            if i + j + k == 1000 and (i**2 + j**2 == k**2):
                print(np.sqrt((i**2 +j**2 +k**2)))
                print(i,j,k)