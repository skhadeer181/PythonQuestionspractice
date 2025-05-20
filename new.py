from os.path import split

print("syed")

# list=[2,4,3,1]
#
# for i in range(len(list)):
#     for j in range(i+1,len(list)):
#         print(list[i],list[j])
#         if list[i]>list[j]:
#             list[i],list[j]=list[j],list[i]
# print(list)

#pallindeome number
# n=(input("Enter a number are string"))
# x=0
# for i in range(len(n)):
#     if n[i]!=n[len(n)-i-1]:
#         print(n[i],len(n)-i-1)
#         x=1
#         break
# if x==1:
#     print("not pallindrome")
# else:
#     print("pallindrome")

# a=[2,8,3,5,7]
# k=8
# for i in range(len(a)):
#     for j in range(i+1,len(a)):
#         if a[i]+a[j]==k:
#             print(a[i],a[j])

# Input='the sky is blue'
# Input=Input.split()
# Input=list(Input)
# Input=Input[::-1]
# print(Input)
# Input=' '.join(Input)
# print(Input)

# str1=" /*apples are & found% only @red & green"
# s=''
# for i in str1:
#     if (i>='a' and i<='z') or (i==' ') :
#         s=s+i
# print(s)

# name = 'khadeer'
# dict1={}
# for i in name:
#     # if len(dict1)==0:
#     #     dict1[name[i]]=i
#     if i in dict1:
#         dict1[i]=dict1[i]+1
#     else:
#         dict1[i] = i

# name='khadeer'
# ch={}
# for i in name:
#     if i in ch:
#         ch[i]=ch[i]+1
#
#     else:
#         ch[i]=1
# print(ch)





# list1=[2,4,3,1]
# n=len(list1)
# for i in range(n):
#     for j in range(i+1,n):
#         if list1[i]>list1[j]:
#             list1[i],list1[j]=list1[j],list1[i]
#
# print(list1)



# pallindrome number

# n=str(input("enter a number"))
# is_pallindrome=True
# for i in n:
#
#     if i!=i-1:
#         is_pallindrome=False
#         break
# if is_pallindrome==True:
#     print("it is a pallindrome number")
# else:
#     print("it is not a pllindrome number")

# a=[2,8,3,5,7]
# k=8
# n=len(a)
# for i in range(n):
#     for j in range(i+1,n):
#         if a[i]+a[j]==k:
#             print(a[i],a[j])


# Input='the sky is blue'
# Input=Input.split()
# Input=Input[::-1]
# Input=' '.join(Input)
# print(Input)


# str1=" /*apples are & found% only @red & green"
# s=' '
# for i in str1:
#     if (i>='a' and i<='z') or (i>='A' and i<='Z') or (i==' '):
#         s=s+i
# print(s)

# name = 'khadeer'
# dict_new={}
# for i in name:
#     if i not in dict_new:
#         dict_new[i]=1
#     else:
#         dict_new[i]=dict_new[i]+1
#
# print(dict_new)

# write a decorator program
# def decorator_fun(orginal_funct):
#     def wrapper_fun():
#         print('before fuction call')
#         orginal_funct()
#         print('after function call')
#     return wrapper_fun
#
# @decorator_fun
# def say_hello():
#     print('hello')
#
# say_hello()


# str2='you are fucking asshole'
# str2=str2.split()
# print(str2)
# str2=''.join(str2)
# print(str2)
# dict2={}
# for i in str2:
#     if i not in dict2:
#         dict2[i]=1
#     else:
#         dict2[i]=dict2[i]+1
#
# print(dict2)

# listOfDict=[{'name':'Vikash','sal':10},
# {'name':'Vikash1','sal':9},
# {'name':'Vikash2','sal':11},
# {'name':'Vikash3','sal':14},
# {'name':'Vikash4','sal':13}]
#
# listOfDict=sorted(listOfDict,key=lambda x:x['sal'])
# print(listOfDict)

# in list find second highest number

# l3=[3,9,33,64,5,2]

# n=len(l3)
# first=0
# second=0
# if n<=2:
#     print("please enter list more than 2 values")
# for i in range(n):
#     if  l3[i]>first:
#         first=l3[i]
# print(first)
#
# for j in range(n):
#     if first!=l3[j]:
#         if l3[j]>second:
#             second=l3[j]
# print(second)

# Generator

# def sqr(n):
#     for i in range(1,n+1):
#         yield i*i
# a=sqr(3)
# print(next(a))
# print(next(a))
# print(next(a))



# def sqr(n):
#     for i in range(1,n+1):
#         yield i*i
# a=sqr(5)
# print(next(a))
# print(next(a))
# print(next(a))

# iter_list=iter(['A','B','C'])
# print(next(iter_list))
# print(next(iter_list))
# print(next(iter_list))

# class Person:
#     def __int__(self,name):
#         self.name=name
#     def say_hi(self):
#         print("Hello my name is",self.name)
# p=Person("Nitin")
# p.say_hi()



# 1.single inheritance
class Animal:
    def sound(self):
        print('Animal makes sound')
class Dog(Animal):
    def bark(self):
        print('bark')
d=Dog()
d.bark()
# 2.multiple inheritance
# 3.multilevel inheritance
# 4.hierarchial inheritance
# 5.hybdrid inheritance






