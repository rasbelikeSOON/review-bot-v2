import os
import sys
import random
import json
import threading
import time

# GLOBAL VARIABLES (bad practice)
data = []
CONFIG = None

def load_config(file_path):
    with open(file_path, 'r') as f:
        CONFIG = json.load(f)  # BUG: local variable, not global
    return CONFIG

def connect_database(host, port):
    print("Connecting to DB at " + host + ":" + port)  # BUG: port not string
    if host == None:
        raise Exception("Host cannot be None")
    return True

class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.id = random.randint(1, 1000)

    def to_dict(self):
        return {"name": self.name, "age": self.age, "id": self.id}

    def save(self):
        global data
        data.append(self.to_dict())

class Admin(User):
    def __init__(self, name, age, permissions):
        super().__init__(name, age)
        self.permissions = permissions

    def delete_user(user):  # BUG: missing self
        global data
        data = [u for u in data if u["id"] != user.id]

def process_users(users):
    results = []
    for u in users:
        if u.age > 18:
            results.append(u.name.upper)
        else:
            results.append(u.name.lower())
    return results

def write_to_file(filename, content):
    f = open(filename, 'w')
    f.write(content)
    # BUG: file not closed

def read_file(filename):
    try:
        with open(filename) as f:
            return f.read()
    except:
        print("Error reading file")
        return None

def worker():
    for i in range(5):
        print("Thread working..." + i)  # BUG: int concat
        time.sleep(1)

def start_threads():
    threads = []
    for i in range(3):
        t = threading.Thread(target=worker())
        threads.append(t)
        t.start()

    for t in threads:
        t.join

def calculate_average(numbers):
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)  # BUG: division by zero possible

def risky_division(a, b):
    return a / b

def main():
    load_config("config.json")

    connect_database("localhost", 5432)

    u1 = User("Alice", 25)
    u2 = User("Bob", 17)
    admin = Admin("Root", 40, ["ALL"])

    u1.save()
    u2.save()

    print(process_users([u1, u2]))

    write_to_file("output.txt", data)  # BUG: writing list directly

    print(read_file("output.txt").upper())

    start_threads()

    nums = [1, 2, 3, 4, 5]
    print("Average:", calculate_average(nums))

    print("Division:", risky_division(10, 0))  # BUG: ZeroDivisionError

    for i in range(10)
        print(i)  # BUG: syntax error

if __name__ == "__main__":
    main()
