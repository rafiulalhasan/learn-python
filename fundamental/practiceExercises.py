# Exercise 1: Basic Operations->Task: Write a function that takes two numbers and returns their sum, difference, product, and quotient.
def calculate(a, b):
    return {
        "sum": a + b,
        "difference": a - b,
        "product": a * b,
        "quotient": a / b if b != 0 else "Cannot divide by zero"
    }

result = calculate(10, 5)
print(result)
# Output: {'sum': 15, 'difference': 5, 'product': 50, 'quotient': 2.0}

# Exercise 2: List Manipulation->Task: Write a function that takes a list of numbers and returns a new list with only even numbers squared.
def even_squares(numbers):
    return [x**2 for x in numbers if x % 2 == 0]

result = even_squares([1, 2, 3, 4, 5, 6])
print(result)  # Output: [4, 16, 36]

# Exercise 3: Dictionary Operations->Task: Create a function that counts word frequency in a sentence.
def word_count(sentence):
    words = sentence.lower().split()
    frequency = {}
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1
    return frequency

result = word_count("the quick brown fox jumps over the lazy dog")
print(result)
# Output: {'the': 2, 'quick': 1, 'brown': 1, 'fox': 1, 'jumps': 1, 'over': 1, 'lazy': 1, 'dog': 1}

# Exercise 4: File Processing->Task: Write a program that reads a file and counts the number of lines and words.
def count_file_stats(filename):
    try:
        with open(filename, "r") as file:
            lines = file.readlines()
            line_count = len(lines)
            word_count = sum(len(line.split()) for line in lines)
            return {"lines": line_count, "words": word_count}
    except FileNotFoundError:
        return "File not found"

stats = count_file_stats("data.txt")
print(stats)

# Exercise 5: Class Implementation->Task: Create a BankAccount class with deposit, withdraw, and balance methods.
class BankAccount:
    def __init__(self, account_number, initial_balance=0):
        self.account_number = account_number
        self.balance = initial_balance
    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return f"Deposited ${amount}. New balance: ${self.balance}"
        return "Invalid deposit amount"
    
    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            return f"Withdrew ${amount}. New balance: ${self.balance}"
        return "Insufficient funds or invalid amount"
    
    def get_balance(self):
        return f"Account {self.account_number} balance: ${self.balance}"

account = BankAccount("12345", 1000)
print(account.deposit(500))   # Output: Deposited $500. New balance: $1500
print(account.withdraw(200))  # Output: Withdrew $200. New balance: $1300
print(account.get_balance())  # Output: Account 12345 balance: $1300