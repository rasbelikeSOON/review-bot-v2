import os
import sys
import random
import json
import threading
import time

data = []
CONFIG = None


# ---------------- CONFIG ----------------
def load_config(file_path):
    global CONFIG
    try:
        with open(file_path, 'r') as f:
            CONFIG = json.load(f)
    except FileNotFoundError:
        print("Config file not found. Using default config.")
        CONFIG = {}
    except json.JSONDecodeError:
        print("Invalid JSON format in config file.")
        CONFIG = {}
    except PermissionError:
        print("Permission denied when accessing config file.")
        CONFIG = {}
    return CONFIG


# ---------------- DATABASE ----------------
def connect_database(host, port):
    if host is None:
        raise ValueError("Host cannot be None")

    # Simulated connection (replace with real DB like psycopg2)
    try:
        print(f"Connecting to DB at {host}:{port}")
        # Simulate failure condition
        if port <= 0:
            raise ConnectionError("Invalid port")
        return {"host": host, "port": port, "status": "connected"}
    except Exception as e:
        print(f"Database connection failed: {e}")
        return None


# ---------------- MODELS ----------------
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

    def delete_user(self, user):
        global data
        before = len(data)
        data = [u for u in data if u["id"] != user.id]

        if len(data) == before:
            print(f"User with id {user.id} not found.")
        else:
            print(f"User with id {user.id} deleted.")


# ---------------- PROCESSING ----------------
def process_users(users):
    results = []
    for u in users:
        if u.name is None:
            results.append("UNKNOWN")
            continue

        if u.age > 18:
            results.append(u.name.upper())
        else:
            results.append(u.name.lower())
    return results


# ---------------- FILE HANDLING ----------------
def write_to_file(filename, content):
    try:
        with open(filename, 'w') as f:
            f.write(json.dumps(content, indent=2))
    except PermissionError:
        print("Permission denied while writing file.")
    except Exception as e:
        print(f"Unexpected error writing file: {e}")


def read_file(filename):
    try:
        with open(filename, 'r') as f:
            return f.read()
    except FileNotFoundError:
        print("File not found.")
    except PermissionError:
        print("Permission denied while reading file.")
    except OSError as e:
        print(f"OS error: {e}")
    return None


# ---------------- THREADING ----------------
def worker():
    try:
        for i in range(5):
            print(f"Thread working... {i}")
            time.sleep(1)
    except RuntimeError as e:
        print(f"Thread runtime error: {e}")


def start_threads():
    threads = []
    for _ in range(3):
        t = threading.Thread(target=worker)
        threads.append(t)
        t.start()

    for t in threads:
        t.join()


# ---------------- CALCULATIONS ----------------
def calculate_average(numbers):
    if not numbers:
        return 0

    if not all(isinstance(n, (int, float)) for n in numbers):
        raise TypeError("All elements must be numeric")

    return sum(numbers) / len(numbers)


def risky_division(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return None


# ---------------- MAIN ----------------
def main():
    load_config("config.json")

    db = connect_database("localhost", 5432)
    if not db:
        print("Exiting due to DB failure.")
        return

    u1 = User("Alice", 25)
    u2 = User("Bob", 17)
    u3 = User(None, 30)  # edge case
    admin = Admin("Root", 40, ["ALL"])

    u1.save()
    u2.save()
    u3.save()

    print(process_users([u1, u2, u3]))

    write_to_file("output.txt", data)

    content = read_file("output.txt")
    if content:
        print(content.upper())

    start_threads()

    nums = [1, 2, 3, 4, 5]
    print("Average:", calculate_average(nums))

    print("Division:", risky_division(10, 0))

    for i in range(10):
        print(i)


if __name__ == "__main__":
    main()
