# The longest consecutive sequence

# numbers = [100, 4, 500, 29, 85, 1, 3, 2]

# num_set = set(numbers)
# longest = 0

# for num in num_set:

#     if num - 1 not in num_set:

#         current = num
#         length = 1

#     while current + 1 in num_set:
#         current += 1
#         length +=1

#     longest = max(longest,length)

# print(longest)

# Maximum subarray sum

# numbers = [-2, 1, -3, 4, -1, 2, -4, 5, 3]
# current = numbers[0]
# maximum = numbers[0]

# for i in range(1, len(numbers)):

#     current = max (numbers [i], current + numbers[i])

#     maximum = max(maximum, current)

# print(maximum)

#WAP TO PRINT THIRD,FIFTH AND SEVENTH ELEMENT FROM A LIST
#USING ENUMERATE FUNCTION.

# l = [1, 2, 3, 4, 5, 6, 7, 8]

# for i, item in enumerate(l):
#      if i== 2 or i == 5 or i == 7:
#          print(item)


# longest palindrome substring

# text = "babad"

# longest = ""

# for i in range(len(text)):

#     for j in range(i + 1, len(text) + 1):

#         substring = text[i:j]

#         if substring == substring[::-1]:

#             if len(substring) > len(longest):
#                 longest = substring

# print(longest)

# all subarrays with given sum

# numbers = [1, 2, 3, 6, 2]
# target = 5

# for i in range(len(numbers)):

#     total = 0

#     for j in range(i, len(numbers)):
#         total += numbers[j]

#         if total == target:
#             print(numbers[i:j+1])

# majority element

# numbers = [32, 45, 76, 99, 57]

# candidate = None
# count = 0

# for num in numbers:

#     if count == 0:
#         candidate = num

#     if num == candidate:
#         count += 1

#     else:
#         count  -= 1

# print(candidate)

# Find two numbers whose sum is target

# numbers = [2, 7, 11, 15]
# target = 9

# seen = {}

# for num in numbers:

#     required = target - num

#     if required in seen:
#         print(required, num)
#         break

#     seen[num] = True

#   elements greater than all elements to their right

# numbers = [16, 20, 4, 6, 8]

# result = []

# for i in range(len(numbers)):
#     greater = True

#     for i in range(len(numbers)):

#         greater = True

#         for j in range(i + 1, len(numbers)):

#             if numbers[i] <= numbers[j]:
#                 greater = False
#                 break

#         if greater:
#             result.append(numbers[i])

# print(result)

# the first missing positive number

# numbers = [3, 4, -1, 1]

# positive = set(numbers)

# number = 1

# while number in positive:
#     number += 1

# print(number)

# common characters between two strings

# str1 = "hello"
# str2 = "world"

# common = ""

# for ch in str1:

#     if ch in str2 and ch not in common:
#         common += ch

# print(common)

# leaders in an array

# numbers = [16, 17, 4, 4, 6, 7, 8]

# leaders = []

# maximum = numbers[-1]
# leaders.append(maximum)

# for i in range(len(numbers) - 2, -1, -1):

#     if numbers[i] > maximum:
#         maximum = numbers[i]
#         leaders.append(numbers[i])

# leaders.reverse()

# print(leaders)

# Find longest substring containing only unique characters.

# text = "pwwkew"

# seen = set()
# left = 0
# longest = 0

# for right in range(len(text)):

#     while text[right] in seen:
#         seen.remove(text[left])
#         left +=1

#     seen.add(text[right])

#     longest = max(longest, right - left + 1)

# print(longest)

# E-commerce Order System

# class product:

#     def __init__(self, name, price, quantity):
#         self.name = name
#         self.price= price
#         self.quantity = quantity

#     def total_price(self):
#         return self.price * self.quantity

# class order:

#     def __init__(self, customer):
#         self.customer = customer
#         self.products = []

#     def add_product(self, product):
#         self.products.append(product)

#     def calculate_total(self):

#         total = 0

#         for product in self.products:
#             total += product.total_price()

#         return total 

#     def apply_discout(self, discount):

#         total = self.calculate_total()

#         return total - (total * discount / 100)
# order = order("Tushar")

# p1 = product("laptop", 50000, 1)
# p2 = product("Mouse", 1000, 2)
# p3 = product("keyboard", 2000, 3)


# order.add_product(p1)
# order.add_product(p2)
# order.add_product(p3)

# print("Total:", order.calculate_total())

# print("Final:", order.apply_discout(50))

# Rearrange positive and negative numbers

# numbers = [1, -2, 3, -4, 5, -6, -28,-49,99,1010]

# positive = []
# negative = []

# for num in numbers:

#     if num >= 0:
#         positive.append(num)
#     else:
#         negative.append(num)

# result = positive + negative

# print(result)

# common elements between two list

# a = [1, 2, 3, 4]
# b = [3, 4, 5, 6]

# common = []

# for num in a:
#     if num in b:
#         common.append(num)

# print(common)

# Count even and odd numbers

# numbers = [1, 2, 3, 4, 5, 6]

# even = 0
# odd = 0

# for num in numbers:
#     if num % 2 == 0:
#         even += 1
#     else:
#         odd += 1

# print("Even:", even)
# print("odd:", odd)

# Group Anagrams

# words = [ "tea", "tan","ate","nat","bat"]

# groups = {}

# for word in words:

#     key = ''.join(sorted(word))

#     if key not in groups:
#         groups[key] = []

#     groups[key].append(word)

# print(list(groups.values()))


# Sort list of tuples according to second value

# data = [
#     ("A", 1.4),
#     ("B", 1.3),
#     ("c", 1.6),
#     ("D", 1.1),
# ]

# result = sorted(data, key=lambda x: x[1])

# print(result)

#Encapsulation / OOPS.

# class Bank:
#     def __init__(self, balance):
#         self.__balance = balance

#     def get_balance(self):
#         return self.__balance

# account = Bank(8000)

# print(account.get_balance())
# print(account._Bank__balance)

# Class Variable vs Instance Variable

# class Employee:
#     company = "ABC"

#     def __init__(self, name):
#         self.name = name

# e1 = Employee("Aman")
# e2 = Employee("Riya")

# e1.company = "XYZ"

# print(e1.company)
# print(e2.company)
# print(Employee.company)

# # Constructor Inheritance
# class Parent:
#     def __init__(self):
#         print("Parent constructor")

# class Child(Parent):
#     def __init__(self):
#         print("Child constructor")
#         super().__init__()
# obj = Child()

# Number and mathematical problems
# def divisor_sum(n):
#     total = 0

#     for i in range(1, n):
#         if n % i == 0:
#             total += i

#     return total

# a, b = 220, 284

# if divisor_sum(a) == b and divisor_sum(b) == a:
#     print("Amicable Numbers")
# else:
#     print("Not Amicable")
# the majority element

# def majority_element(nums):
#     candidate = None
#     count = 0
#     for n in nums:
#         if count == 0:
#             candidate = n

#         if n == candidate:
#             count += 1

#         else:
#             count -= 1

#     return candidate


# print(majority_element([2, 2, 1, 1, 2, 2, 2]))

# Demonstrate runtime polymorphism.

# class Developer:
#     def work(self):
#         print ("writing code")

# class Tester:
#     def work(self):
#         print("Testing software ")

# def perform_work(employee):
#     employee.work()

# perform_work(Developer ())

# perform_work(Tester())

# Implement operator overloading using __add__().

# class Number:
#     def __init__(self, value):
#         self.value = value

#     def __add__(self, other):
#         return Number(self.value + other.value)

# n1 = Number(10)
# n2 = Number(20)

# result = n1 + n2
# print(result.value)

# Implement method overriding

# class Bank:
#     def interest_rate(self):
#         return 5

# class SBI(Bank):
#     def interest_rate(self):
#         return 7

# b = SBI()
# print(b.interest_rate) 

# Subarray Sum Equals K
# def subarray_sum(nums, k):
#     freq = {0: 1}
#     total = 0
#     count = 0

#     for num in nums:
#         total += num

#         count += freq.get(total - k, 0)

#     freq[total] = freq.get(total, 0) + 1

#     return count


# print(subarray_sum([1, 2, 3], 3))

# leaders in an array

# arr = [16, 17, 4, 3, 5, 2]

# leaders = []
# maximum = float('-inf')

# for num in reversed(arr):
#     if num > maximum:
#           leaders.append(num)
#     maximum = num

# print(leaders[::-1])

# one string is a rotation of another

# s1 = "ABCD"
# s2 = "CDAB"

# if len(s1) == len(s2) and s2 in s1 + s1:
#      print("Rotation")
# else:
#     print("Not Rotation")

# the longest common prefix

# words = ["flower", "flow", "flight"]

# prefix = words[0]

# for word in words[1:]:
#     while not word.startswith(prefix):
#        prefix = prefix[:-1]

# print(prefix)  

# he second-largest distinct element without sort()

# nums = [10, 5, 20, 8, 15]

# first = second = float('-inf')

# for n in nums:
#     if n > first:
#         second = first
#         first = n

#     elif first > n > second:
#         second = n

# if second == float('-inf'):
#     print("No second-largest element")

# else:
#     print(second)

# the digital root of a number
# n = 9875

# while n >= 10:
#     total = 0

#     while n > 0:
#         total += n % 10
#         n //= 10

# n = total
# print(n)

# decimal to binary without using bin()

# n = 25
# binary = ""

# while n > 0:
#       binary = str(n % 2) + binary
#       n //= 2

# print(binary)

# Remove all characters except alphabets

# s = "Py@th0n#123!"
# result = ""

# for ch in s:
#       if ch.isalpha():
#         result += ch

# print(result)

# the minimum and maximum without using min() or max()

# arr = [12, 5, 28, 3, 19]

# small = large = arr[0]

# for num in arr:
#     if num < small:
#         small = num

#     if num > large:
#         large = num

# print(small, large)

# a string contains only digits without using isdigit()

# s = "123456"
# valid = True

# for ch in s:
#      if ch < '0' or ch > '9':
#         valid = False
#         break

# print(valid)

# whether two numbers are amicable numbers
# def divisor_sum(n):
#     total = 0

#     for i in range(1, n):
#         if n % i == 0:
#             total += i

#         return total
# a, b = 220, 284

# if divisor_sum(a) == b and divisor_sum(b) == a:
#     print("Amicable numbers")
# else:
#     print("Not amicable")

# Flatten a nested list (one level)

# arr = [[1, 2], [3, 4], [5, 6]]

# result = []

# for sublist in arr:
#     for num in sublist:
#         result.append(num)

# print(result)

# the intersection of two lists while preserving duplicates

# a = [1, 2, 2, 3, 4]
# b = [2, 2, 4, 5]

# result = []

# for num in a:
#     if num in b:
#         result.append(num)
#         b.remove(num)

# print(result)

# the maximum consecutive ones

# arr = [1, 1, 0, 1, 1, 1]

# count = maximum = 0

# for num in arr:
#     if num == 1:
#         count += 1
#         maximum = max(maximum, count)
#     else:
#         count = 0

# print(maximum)

# Fibonacci series using iteration

# n = 8
# a, b = 0, 1

# for i in range(n):
#     print(a, end=" ")
#     a, b = b, a + b

# the largest number without using max()

# arr = [12, 45, 7, 89, 34]

# largest = arr[0]

# for num in arr:
#     if num > largest:
#         largest = num

# print(largest)

# Sort employees by salary in descending order
# employees = [
#     {"name": "Amit", "salary": 30000},
#     {"name": "Neha", "salary": 50000},
#     {"name": "Rahul", "salary": 40000}
# ]
# result = sorted(
#     employees,
#     key=lambda x: x["salary"],
#       reverse=True
# )

# for emp in result:
#     print(emp)
# the sum of digits using recursion

# def digit_sum(n):
#     if n == 0:
#          return 0
#     return n % 50 + digit_sum(n // 10)

# print(digit_sum(12345))

# Sort a list of tuples by second element

# data = [("Amit", 80), ("Neha", 95), ("Rahul", 70)]

# result = sorted(data, key=lambda x: x[1])

# print(result)

# the sum of two numbers using lambda

add = lambda a, b: a + b

print(add(10, 20))