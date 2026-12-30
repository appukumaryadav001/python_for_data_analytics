import numpy as np



print ("== Creating Arrays ===")
arr = np.array([10,20,30])
# print(arr[1])

# print(arr+10)
# print(arr**2)

# print(arr.sum())
# print(arr.mean())
# print(arr.min())
# print(arr.max())
# # print(arr[::-1])
# print(np.flip(arr))

# data = np.array([10,-20,30,-10,50])
# clean = data[data>=15]
# print(clean)

# marks = np.array([80,90,-1,75,-1,60])
# marks[marks == -1] = marks[marks != -1].mean()
# print("Filled Missing:",marks)

cities = np.array([" mumbai " ,"PUNE","Delhi"," mUmBai"])
cities = np.char.strip(cities)
cities=np.char.title(cities)
print(cities)
for i in range(len(cities)):
    print(cities[i])