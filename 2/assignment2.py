import numpy as np
#1
def main1():
    i = eval(input("but a list of strings: ").strip())
    u = int(input("but a key: ").strip())
    new = []
    for k in i:
        if len(k) > u:
            new.append(k)
    print(new)
# main1()
# ----------------------------------------------
#2
def main2():
     area("circle",5)
     area("rectangle",4,6)

def area(s,*n):
        a = 0
        if s == "circle":
            pi = np.pi
            a = pi*n[0]**2
            print(a)
        elif s == "rectangle":
            a = n[0] * n[1]
            print(a)
        else:
            print("idk")
# main2()
# ------------------------------------------------------------
#  3 مش موحودة
# 4
def main4():
    i = input("main: ").strip()
    userName,Domain = i.split("@")
    print(f"Username: {userName} ,Domain: {Domain}")
# main4()
# ---------------------------------------------------------
# 5
def main5():
    i = input("ur list is ? :").strip()
    l = eval(i)
    sum = 0
    for key in l:
        if type(key) == int:
            sum += key
    print(sum)
# main5()
# -----------------------------------------------------
# 6
# 7 
# def main6():
#     class Restaurant :
# انا لسه مذاكرتش oop لو لحقت هحلهم لو لا هحلهم برا الاساينمنت 

