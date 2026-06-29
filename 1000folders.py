import os
path=os.getcwd()
path=path+"\\temp"
print("hello",path)
os.mkdir(path)
for i in range (1,1001):
    os.mkdir(path+f"\\{i}")
