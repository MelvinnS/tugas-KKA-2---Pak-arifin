#Test case 1 : write a function to check if a number is even or odd

def check_number(n): return f"The number is {'Even' if n % 2 == 0 else 'Odd'}"

print(check_number(4))
print(check_number(7))

#Test case 2 : write a function to check if a number is positive, negative, or zero

def check_sign(n): return f"The number is {'Positive' if n > 0 else 'Negative' if n < 0 else 'Zero'}"

print(check_sign(10))   
print(check_sign(-5))   
print(check_sign(0))    

#Test case 3 : write a function to check for anagrams

def are_anagrams(str1, str2): return sorted(str1) == sorted(str2)

print(are_anagrams("listen", "silent"))
print(are_anagrams("hello", "world"))

#Test case 4 : write a function to calculate the factorial of a number

def factorial(n): return 1 if n == 0 else n * factorial(n - 1)

print(factorial(5))
print(factorial(0))

#Test case 5 : write a function to check if a string is a palindrome

def is_palindrome(s): return s == s[::-1]

print(is_palindrome("racecar"))
print(is_palindrome("hello"))  

#Test case 6 : write a function if a number is an Armstrong number

def is_armstrong(n): return n == sum(int(digit) ** len(str(n)) for digit in str(n))
print(is_armstrong(153))
print(is_armstrong(370))
print(is_armstrong(123))

#Test case 7 : : create a class to represent a Bank Account with deposit and withdrawal methods

class BankAccount:
    def _init_(self, owner):
        self.owner = owner
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount
        return f"Deposited: {amount}. New balance: {self.balance}"

    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient funds"
        self.balance -= amount
        return f"Withdrew: {amount}. New balance: {self.balance}"

account = BankAccount("fallskie")
print(account.deposit(1000))
print(account.withdraw(500))
print(account.withdraw(600))

#Test case 8 : create a class to represent a Student with methods to add grades and calculate the average

class Student:
    def _init_(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)
        return f"Added grade: {grade}"

    def average(self):
        return sum(self.grades) / len(self.grades) if self.grades else 0
    
student = Student("Alice")
print(student.add_grade(90))
print(student.add_grade(80))
print(student.add_grade(70))
print(student.average())