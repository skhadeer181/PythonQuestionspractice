# l = [1, 4, 7, 8, 3]
# k = 11
# for i in range(len(l)):
#     for j in range(i+1,len(l)):
#         if l[i]+l[j]==11:
#             print(l[i],l[j])

# 2. Missing numbers from a range
# Question: Find missing numbers between 1 and the max number in the list.

# li = [1, 5, 8, 2, 4, 22]
# output=[]
# for i in range(1,li[::-1][0]+1):
#     output.append(i)
#
# print(output)


#  3. First non-repeating character
# Question: Find the first character that doesn’t repeat.

# Input = 'NONSTOPSTEPS'
# dict_new = {}
# for i in Input:
#      if i not in  dict_new:
#          dict_new[i]=1
#      else:
#         dict_new[i]=dict_new[i]+1
# print(dict_new)
#
# for i,j in dict_new.items():
#     # print(i,j)
#     if j==1:
#         print(i)

# 4. Character frequency in compressed format
# Question: Count letters and output in a compressed format like a2b2c1.
# Output= 'a2b2c1d1e1f1'
# Input='abbcdefa'
# Input=list(Input)
# Input.sort()
# print(Input)
# output=[]
# s=''
# for i in range(len(Input)):
#     # print(Input[i].count())
#     if Input[i] not in output:
#         output.append(Input[i])
#         output.append(str(Input.count(Input[i])))
#         # output.append(s)
# # s=''.join(str(output))
# # print(output)
# print(''.join(output))


#  5. Find duplicates in a list
# Question: Identify all duplicate elements.
#
# Input=[1, 8, 3, 9, 2, 3, 7, 1, 2, 0, 10, 7]
#
# # Output=[3, 1, 2, 7]
# notduplicate=[]
# duplicate=[]
# for i in Input:
#     if i not in duplicate:
#         duplicate.append(i)
#     else:
#         notduplicate.append(i)
#
# print(notduplicate)
# print(duplicate)

# Input=[3, 2, 1, 6, 4, 0, 5, 9, 10]
# Output=[]
# # Output=[3, 6, 9, 10]
# max=0
# for i in Input:
#     if i>max:
#         max=i
#         Output.append(max)
# print(Output)

# l1=[80,10]
# l2=[10,20]
# l1.extend(l2)
# print(l1)
# for i in l1:
#     if l1.count(i)==2:
#         l1.remove(i)
# print(l1)

# # Place negative numbers at end
# Input=[1, -1, 0, 2, -1]
# output=[]
# for i in Input:
#     if i<0:
#         Input.remove(i)
#         Input.append(i)
# print(Input)


# Input='venkataramaiah'
# output=''
# # # Output: 'haaiamaratkanev'
# for i in Input:
#     output=i+output
# print(output)

# Input='my name is venkataramaiah'
# lastwordlen=Input.split()
# print(len(lastwordlen[::-1][0]))


# # 13. Separate letters and digits
# Input='3D5X6G2'
# letters=[]
# digits=[]
# for i in Input:
#     if i.isnumeric():
#            digits.append(i)
#     else:
#         letters.append(i)
# print(digits)
# print(letters)


# Encapsulation

# class Atm:
#     def __init__(self):
#         self.__pin=500
#
#     def Withdraw(self):
#         print(self.__pin)
#
# obj=Atm()
# obj.Withdraw()


# polimorphism

# class Dog:
#     def speak(self):
#         print("DOg")
# class Cat:
#     def speak(self):
#         print("Cat")
#
# def make_sound(animal):
#     animal.speak()
# make_sound(Dog())
# make_sound(Cat())

# from abc import ABC, abstractmethod
#
# class Car(ABC):
#     @abstractmethod
#     def start(self):
#         pass
# class  Tesla(Car):
#     def start(self):
#         print("Tesla started silently")
# t=Tesla()
# t.start()
#


from enum import Enum, auto


class DiscountType(Enum):
    STANDARD = auto()
    SEASONAL = auto()
    WEIGHT = auto()


def get_discounted_price(cart_weight, total_price, discount_type):
    # print(discount_type.STANDARD,discount_type.SEASONAL)
    if cart_weight > 10:
        return total_price - 18 / 100 * total_price
    elif cart_weight <= 10:
        return total_price - 6 / 100 * total_price
    elif discount_type.STANDARD == "Standard Discount":
        return total_price - 6 / 100 * total_price
    elif discount_type.SEASONAL == "Seasonal Discount":
        return total_price - 12 / 100 * total_price
    else:
        return total_price - 12 / 100 * total_price


print(get_discounted_price(12, 100, DiscountType.WEIGHT))