import os
import sys
import random
import json
import threading
import time

# GLOBAL VARIABLES
data = []
CONFIG = None

def load_config(file_path):
    global CONFIG
    try:
        with open(file_path, 'r') as f:
            CONFIG = json.load(f)
    except FileNotFoundError:
        CONFIG = {}
    return CONFIG

def connect_database(host, port):
    if host is None:
        raise ValueError("Host cannot be None")
    print(f"Connecting to DB at {host}:{port}")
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

    def delete_user(self, user):  # FIXED: added self
        global data
        data = [u for u in data if u["id"] != user.id]

def process_users(users):
    results = []
    for u in users:
        if u.age > 18:
            results.append(u.name.upper())  # FIXED: call method
        else:
            results.append(u.name.lower())
    return results

def write_to_file(filename, content):
    with open(filename, 'w') as f:  # FIXED: auto close
        f.write(json.dumps(content, indent=2))  # FIXED: serialize list

def read_file(filename):
    try:
        with open(filename) as f:
            return f.read()
    except Exception as e:
        print(f"Error reading file: {e}")
        return None

def worker():
    for i in range(5):
        print(f"Thread working... {i}")  # FIXED: string formatting
        time.sleep(1)

def start_threads():
    threads = []
    for i in range(3):
        t = threading.Thread(target=worker)  # FIXED: no ()
        threads.append(t)
        t.start()

    for t in threads:
        t.join()  # FIXED: call method

def calculate_average(numbers):
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)

def risky_division(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return None

def main():
    load_config("config.json")

    connect_database("localhost", 5432)

    u1 = User("Alice", 25)
    u2 = User("Bob", 17)
    admin = Admin("Root", 40, ["ALL"])

    u1.save()
    u2.save()

    print(process_users([u1, u2]))

    write_to_file("output.txt", data)

    content = read_file("output.txt")
    if content:
        print(content.upper())

    start_threads()

    nums = [1, 2, 3, 4, 5]
    print("Average:", calculate_average(nums))

    print("Division:", risky_division(10, 0))

    for i in range(10):  # FIXED: added colon
        print(i)

if __name__ == "__main__":
    main()
