# name=input("whats your name ? ")
# color=input("whats your favourite color ? ")
# print(name  + "likes" + color)

# birth_year=input('birth year: ')
# age = 2025 - int(birth_year)
# print (age)


# name=input("enter your name : ")
# age=(input("enter your age : "))
# address=input("enter your address : ")
# print(name)
# print(age)
# print(address)


# a=int(input("enter value of a : "))
# b=int(input("enter value of b : "))
# c=int(input("enter value of c : "))
# d=(a*b*c)
# e=(a+b+c)
# f=(d/e)
# print(d)
# print(e)
# print(f)


# income=int(input ("enter your income : "))
# if (income<7000):
#     print("you will get scholarship")
# else:
#     print("you don't get scholarship")   

# score=int(input("score"))
# if (score<35):
#     print("poor student")
# elif(score<70):
#     print("average student")  
# elif(score>70 and score<100) :
#     print("good student")    
# else:
#     print("invalid")

# a=int(input("enter a : "))
# b=int(input("enter b : "))
# operation=input("add/sub/mul/div : ")
# if(operation =="add"):
#    print(a+b)
# elif( operation=="sub") : 
#    print(a-b) 
# elif(operation=="div") :
#    print(a/b)  
# elif (operation=="mul")   :
#    print(a*b)
# else:
#    print("invalid")
   

# score  =int(input("enter percentage: "))
# if(score >=70):
#     name=input("enter your name: ")
#     age=input("enter your age: ")
#     location=input("enter your location: ")
#     print ("you are eligible")
# else:
#     print("you are not eligible")    

# salary = int(input("enter your salary: "))
# age=int(input("enter your age: "))
# if(salary>=20000 or age<=25):
#     print("you are eligible for loan")
# else:
#     print("you are not eligibile for loan")    

# tamil=int(input("enter mark of tamil: "))
# english=int(input("enter mark of english: "))
# maths=int(input("enter mark of maths: "))
# science=int(input("enter mark of science: "))
# social=int(input("enter mark of social: "))
# a=(tamil+english+maths+science+social/5)
# if(a<35):
#     print("Adtional class needed")
# else:
#     print("you are good to go")  
# 
#  
# FOR LOOP

# for i in "apple":
#     print(i) 

# for i in range(5):
#     print(i)

# for i in range(1,11):
#     print(i,"*2 =",i*2)

# for i in range(8+1,15):
#     print(i)


# for i in range(1,11):
#     if i % 2 == 0:
#         print(i, "is even")
#     else:
#         print(i, "is odd")

# count even numbers
count = 0
for i in range(1,5):
    if i % 2 == 0:
        count=count + 1
    print(  count)