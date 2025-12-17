my_name = "Ian Mwendwa"
print(f"1. My name is: {my_name}")
num_a = 50
num_b = 10
print(f"\n2. Numbers: {num_a}, {num_b}")
print(f"   Sum: {num_a + num_b}")
print(f"   Difference: {num_a - num_b}")
print(f"   Product: {num_a * num_b}")
print(f"   Division: {num_a / num_b}")
x = 5
y = 10
print(f"\n3. Before swap: x={x}, y={y}")
x, y = y, x
print(f"   After swap: x={x}, y={y}")
age = 22
status = "Adult" if age >= 18 else "Minor"
print(f"\n4. Age {age} is a: {status}")
target_string = "programming"
count_g = target_string.count('g')
print(f"\n5. 'g' appears {count_g} times in '{target_string}'")
str_value = "100"
int_value = int(str_value) + 25
print(f"\n6. Converted integer + 25: {int_value}")
number_list = [4, 9, 1, 7, 3]
largest_number = max(number_list)
print(f"\n7. Largest number in {number_list}: {largest_number}")
original_list = [1, 2, 3, 4, 5]
reversed_list = original_list[::-1]
print(f"\n8. Reversed list: {reversed_list}")
person_dict = {"name": "Sara", "age": 28, "country": "Canada"}
print(f"\n9. Age from dictionary: {person_dict['age']}")
my_tuple = (2, 4, 6, 8)
my_list = list(my_tuple)
print(f"\n10. Tuple converted to list: {my_list}")
def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"
print(f"\n11. Number 17 is: {check_even_odd(17)}")
def check_sign(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    else:
        return "Zero"
print(f"12. Number -5 is: {check_sign(-5)}")
def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
print(f"13. Year 2024 is a leap year: {is_leap_year(2024)}")
print(f"    Year 1900 is a leap year: {is_leap_year(1900)}")
def find_greater(n1, n2):
    if n1 > n2:
        return f"{n1} is greater than {n2}"
    elif n2 > n1:
        return f"{n2} is greater than {n1}"
    else:
        return f"{n1} and {n2} are equal"
print(f"14. Comparing 15 and 8: {find_greater(15, 8)}")
def check_marks(marks):
    return "Pass" if marks >= 50 else "Fail"
print(f"15. Marks 55 result: {check_marks(55)}")
def check_vowel_consonant(char):
    char_lower = char.lower()
    if len(char) == 1 and char_lower.isalpha():
        if char_lower in 'aeiou':
            return f"'{char}' is a Vowel"
        else:
            return f"'{char}' is a Consonant"
    else:
        return "Not a single letter"
print(f"16. Check 'E': {check_vowel_consonant('E')}")
def largest_of_three(a, b, c):
    if a >= b:
        if a >= c:
            return a
        else:
            return c
    else:
        if b >= c:
            return b
        else:
            return c
print(f"17. Largest of (4, 12, 7) is: {largest_of_three(4, 12, 7)}")
def check_start_end(s):
    return s.startswith('A') and s.endswith('Z')
print(f"18. Check 'APPRENTICEZ': {check_start_end('APPRENTICEZ')}")
print("\n19. Numbers 1 to 10 (for loop):")
output_19 = []
for i in range(1, 11):
    output_19.append(str(i))
print(" ".join(output_19))
print("\n20. Multiplication table of 7:")
for i in range(1, 11):
    print(f"    7 x {i:2} = {7*i}")
sum_list = [10, 20, 30, 40, 50]
total_sum = 0
for num in sum_list:
    total_sum += num
print(f"\n21. Sum of {sum_list}: {total_sum}")
target_string_22 = "Python"
print("\n22. Characters of 'Python':")
for char in target_string_22:
    print(f"    {char}")
while_list = ["apple", "banana", "cherry"]
print(f"\n23. Elements of {while_list} (while loop):")
index = 0
while index < len(while_list):
    print(f"    {while_list[index]}")
    index += 1
def factorial(n):
    if n < 0: return "Undefined"
    if n == 0: return 1
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
print(f"\n24. Factorial of 5: {factorial(5)}")
print("\n25. Numbers (1-30) divisible by 2 and 3:")
divisible_numbers = []
for num in range(1, 31):
    if num % 2 == 0 and num % 3 == 0:
        divisible_numbers.append(str(num))
print(" ".join(divisible_numbers))
print("\n26. Squares of numbers 1 to 10:")
squares = {}
for i in range(1, 11):
    squares[i] = i * i
print(squares)
print("\n27. All pairs (i, j) from 1 to 3 (nested loops):")
pairs = []
for i in range(1, 4):
    for j in range(1, 4):
        pairs.append(f"({i},{j})")
print(" ".join(pairs))
print("\n28. Loop with else block:")
for i in range(1):
    print("    Loop executed.")
else:
    print("    Done.")
def greet():
    print("29. Hello, World!")
greet()
def greet_name(name):
    print(f"30. Hello, {name}!")
greet_name("Charlie")
def add_numbers(a, b):
    return a + b
print(f"31. Sum of 10 and 5: {add_numbers(10, 5)}")
def largest_three(a, b, c):
    return max(a, b, c)
print(f"32. Largest of (2, 9, 5): {largest_three(2, 9, 5)}")
def sum_list_elements(numbers):
    return sum(numbers)
print(f"33. Sum of [1, 2, 3]: {sum_list_elements([1, 2, 3])}")
def is_prime(n):
    if n <= 1: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
print(f"34. Is 13 prime? {is_prime(13)}")
print(f"    Is 10 prime? {is_prime(10)}")
def filter_even(numbers):
    return [n for n in numbers if n % 2 == 0]
print(f"35. Even numbers from [1, 4, 7, 8]: {filter_even([1, 4, 7, 8])}")
def count_vowels(text):
    vowels = 'aeiouAEIOU'
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count
print(f"36. Vowels in 'Education': {count_vowels('Education')}")
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def introduce(self):
        print(f"\n37. My name is {self.name} and I am {self.age} years old.")
person1 = Person("Alice", 30)
person1.introduce()
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def area(self):
        return self.length * self.width
rect1 = Rectangle(length=4, width=5)
print(f"\n38. Rectangle (4x5) area: {rect1.area()}")
class BankAccount:
    def __init__(self, initial_balance=0):
        self.__balance = initial_balance
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"39. Deposited: ${amount}. New balance: ${self.__balance}")
        else:
            print("39. Deposit failed: Amount must be positive.")
    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print(f"39. Withdrew: ${amount}. New balance: ${self.__balance}")
        elif amount > self.__balance:
            print("39. Withdrawal failed: Insufficient funds.")
        else:
            print("39. Withdrawal failed: Amount must be positive.")
    def check_balance(self):
        print(f"39. Current Balance: ${self.__balance}")
account = BankAccount(100)
account.check_balance()
account.deposit(50)
account.withdraw(20)
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def grade(self):
        result = "Pass" if self.marks >= 50 else "Fail"
        print(f"\n40. Student {self.name} with marks {self.marks}: {result}")
student_pass = Student("Bob", 65)
student_fail = Student("Eve", 48)
student_pass.grade()
student_fail.grade()