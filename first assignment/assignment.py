#1
def main():
    anyway = input("Give me string and nums: ")
    print(sum(anyway))
def sum(a):
    integer = 0
    alpha = ""
    for char in a :
        if(char.isdigit()):
            integer += int(char)
        else:
            alpha += char
    return f"Word: {alpha}, Sum: {integer}"
#main()
#--------------------------------------------------------------------------------------------------------------------------
#2
import string
def main2():
    anyway2 = input("Gimme password: ")
    print(checker(anyway2))
def checker(a):
    if(8 <len(a)< 16):
        counter = 0
        counterP = 0
        for key in a:
            if(key.isupper()):
                counter += 1
                if(key in string.punctuation):
                    counterP += 1
            else:
                if(key in string.punctuation):
                    counterP += 1
                counter += 0
        if(counter > 0):
            if(counterP > 0):
                return "Valid"
            else:
                return "invalid: no punctuation"
        else:
            return "invalid: no uppers"
    else:
        return "nahhh that isn't even a pass for a tv"

#main2()

#--------------------------------------------------------------------------------------------------------------------------
# 3
def main3():
    price =input("price: ")
    member =input("Member(Y/N)? ")
    print(total(price,member))
def total(p,m):
    price = float(p)
    if(m == "Y"):
        if(price < 50):
            return price -(price * (5/100))
        elif( 100 >= price >= 50):
            return price -(price * (15/100))
        elif(price > 100):
            return price -(price * (25/100))
        else:
            return "enter a possible num"
    elif(m =="N"):
        if(price < 50):
            return price
        elif( 100 >= price >= 50):
            return price -(price * (10/100))
        elif(price > 100):
            return price -(price * (20/100))
        else:
            return "enter a possible num"
    elif(m == "N"):
        return price
    else:
        return "enter Y for yes or N for no"

#main3()
#--------------------------------------------------------------------------------------------------------------------------
#4
def main4():
    family = input("family: ").strip()
    friends = input("friends: ").strip()
    print(common(family,friends))
def common(a,b):
    family = a.split(",")
    friends = b.split(",")
    result =[]
    for key in friends:
        for key2 in family:
            if(key.strip() == key2.strip()):
                result.append(key.strip())
    return result
            
# main4()
#-----------------------------------------------------------------------------------------------------------------------------
#5
def main5():
    d = {}
    fillup = eval(input("name and grades").strip())
    
    for key in fillup:
        if key in d:
            d[key] = fillup[key]
        else:
            d[key] = fillup[key]
    print(avrage(d))
def avrage(d):
    n = list(d.keys())[0]
    x = d.get(n)
    sum = 0 
    for key in x:
        sum += key
    avrage = sum/3
    return f"{n}:Average {avrage:.1f}"

# main5()
# ------------------------------------------------------------------------------------------------------------
#6
def main6():
    word1 = input("but two identical strings\nWord1: ").strip()
    word2 = input("Word2: ").strip()
    final = ""
    if(len(word1) > len(word2) or len(word1) < len(word2)):
        print("the length isn't the same")
    else:
        i = 0
        while(i < len(word2)):
            final += word1[i]+ word2[i]
            i += 1
        print(final) 
# main6()
#--------------------------------------------------------------------------------------------------------------
# 7
def main7():
    i = input("but 2 num digit only: ")
    sum = 0
    if(len(i) > 2):
        return "I told u what?!!"
    elif(len(i) < 2):
        return "What the hell mate"
    else:
        for x in i:
            sum += int(x)
        print("sum:", sum)
        if(len(str(sum)) > 1):
            sumnd = str(sum)
            sum = 0
            for x in sumnd:
                sum += int(x)
            print("sum:", sum)

# main7()
#-------------------------------------------------------------------------------------
#8
import ast
def main8():
    u_list = input("enter your list: ")
    intList = ast.literal_eval(u_list)
    emptyL = []
    for i in intList:
        x = 0
        counter = 0
        while  x < len(intList):
            if i == intList[x]:
                counter += 1
            x += 1
        if (i,counter) not in emptyL:
            emptyL.append((i,counter))
    print(emptyL)
# main8()
#--------------------------------------------------------------------------------------------------------------------------------------------------
#9
def main9():
    i = 0
    factor = 1
    num = input("1 num plz:").strip()
    n = int(num)
    if(len(num) > 1):
        print("one num plllz")
    else:
        while i < n:
            factorial = n-i
            fn = factor * factorial 
            if(factor == 1):
                factor += fn -1
            else:
                factor += fn           
            i += 1
        print(factor/n)
# main9()
# ----------------------------------------------------------------------------------------------------------------------------------------------
# 10
# not solved 
def main10():
    total = 0
    IandP = {'apple': 0.5, 'bread': 2.0, 'milk': 1.5}
    user = input("Add to add , Remove to remove: ").strip()
    command , info = user.split()
    if command == "Add":
        x =IandP.get(info.strip())
        total += x
    elif command =="Remove":
        if total != 0: 
            total -= x
        else:
            print("the car is empty")
    print(f"Total:{total}")
# main10()
# ----------------------------------------------------------------------------------------------------------------------------------------
# 11
# not solved
def main11():
    n = input("put down your words: ").strip().lower()
    if(n == n[::-1]):
        print("true")
    else:
        print("false")
    
# main11()
# -----------------------------------------------------------------------------------------------------------------------------------------
# 12
def main12():
    n = input('put a num:')
    i = 1
    x = int(n)
    while i <= x:
        print(str(i) * x)
        i +=1
# main12()
# -----------------------------------------------------------------------------------------------------------------------------------------------------
# 13
def main13():
        n = input("put ur list: ").strip()
        x = eval(n)
        result =[]
        i = 0
        while(i < len(x)):
            if i != 0:
                if(x[i-1] < x[i] > x[i+1]):
                    result.append(x[i])

            i += 1
        print(result)   
# main13()
# -------------------------------------------------------------------------------------------------------------------------------------------------
# 14
def main14():
    n = input("put ur dictinary: ").strip()
    x = eval(n)
    result = {}
    for key in x:
        y = x[key]
        z = str(y)
        if z in result:
            result[z].append(key)
        else:
            li = list(key)
            result[z] = li
    print(result)
# main14()
# ---------------------------------------------------------------------------------------------------------------
# 15
# not right
def main15():
    n = input("put ur words: ").strip().lower()
    d = {}
    for k in n:
        if k == 'a' or k == 'e' or k == 'i'or k == 'o'or k == 'u':
            z = n.index(k)
            if k in d:
                d[k].append(z)
            else:
                li = list(str(z))
                d[k] = li
    print(d)
# main15()
# ---------------------------------------------------------------------------------------------

