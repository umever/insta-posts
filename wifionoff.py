from time import sleep
import os
s=eval(input("Enter Sleep Duration in sec"))
choice=input("input 1 or 0 for turning on/off wifi respectively ")
sleep(s)
if choice==1:
    print(os.system("netsh interface set interface 'Wi-Fi' enabled"))
elif choice==0:
    print(os.system("netsh interface set interface 'Wi-Fi' disabled"))
else:
    print(os.system("netsh interface show interface"))