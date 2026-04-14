import json
import random
import threading
import time
import logging
from typing import List, Optional, Dict, Any

# ---------------- LOGGING SETUP ----------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)


# ---------------- STATE MANAGEMENT ----------------
class AppState:
    """
    Manages application state safely (replaces global variables).
    Thread-safe using internal locking.
    """
    def __init__(self):
        self._data: List[Dict[str, Any]] = []
        self._config: Dict[str, Any] = {}
        self._lock = threading.Lock()

    def add_user(self, user_data: Dict[str, Any]) -> None:
        with self._lock:
            self._data.append(user_data)

    def get_all_users(self) -> List[Dict[str, Any]]:
        with self._lock:
            return list(self._data)

    def delete_user(self, user_id: int) -> bool:
        with self._lock:
            original_len = len(self._data)
            self._data = [u for u in self._data if u["id"] != user_id]
            return len(self._data) < original_len

    def set_config(self, config: Dict[str, Any]) -> None:
        with self._lock:
            self._config = config

    def get_config(self) -> Dict[str, Any]:
        with self._lock:
            return self._config


# ---------------- CONFIG ----------------
def load_config(file_path: str, state: AppState) -> None:
    """
    Load configuration from JSON file into AppState.
    """
    try:
        with open(file_path, 'r') as f:
            config = json.load(f)
            state.set_config(config)
    except FileNotFoundError:
        logging.warning("Config file not found. Using default config.")
        state.set_config({})
    except json.JSONDecodeError:
        logging.error("Invalid JSON format in config.")
        state.set_config({})
    except PermissionError:
        logging.error("Permission denied when reading config.")
        state.set_config({})


# ---------------- DATABASE ----------------
def connect_database(host: str, port: int) -> Optional[Dict[str, Any]]:
    """
    Simulated DB connection (replace with real driver like psycopg2).
    """
    if not host:
        raise ValueError("Host cannot be empty")

    try:
        logging.info(f"Connecting to DB at {host}:{port}")

        if port <= 0:
            raise ConnectionError("Invalid port number")

        # Simulated connection object
        return {"host": host, "port": port, "status": "connected"}

    except ConnectionError as e:
        logging.error(f"Connection error: {e}")
    except OSError as e:
        logging.error(f"OS-level DB error: {e}")
    return None


# ---------------- MODELS ----------------
class User:
    def __init__(self, name: Optional[str], age: int):
        self.name = name
        self.age = age
        self.id = random.randint(1, 100000)

    def to_dict(self) -> Dict[str, Any]:
        return {"name": self.name, "age": self.age, "id": self.id}


class Admin(User):
    def delete_user(self, state: AppState, user: 'User') -> None:
        """
        Delete user safely from shared state.
        """
        deleted = state.delete_user(user.id)
        if deleted:
            logging.info(f"User {user.id} deleted.")
        else:
            logging.warning(f"User {user.id} not found.")


# ---------------- PROCESSING ----------------
def process_users(users: List[User]) -> List[str]:
    """
    Process users safely with validation.
    """
    return [
        (u.name.upper() if u.age > 18 else u.name.lower())
        if u.name else "UNKNOWN"
        for u in users
    ]


# ---------------- FILE HANDLING ----------------
def write_to_file(filename: str, content: Any) -> None:
    try:
        with open(filename, 'w') as f:
            json.dump(content, f, indent=2)
    except (IOError, OSError) as e:
        logging.error(f"File write error: {e}")


def read_file(filename: str) -> Optional[str]:
    try:
        with open(filename, 'r') as f:
            return f.read()
    except (IOError, OSError) as e:
        logging.error(f"File read error: {e}")
    return None


# ---------------- THREADING ----------------
def worker(thread_id: int, state: AppState) -> None:
    """
    Thread-safe worker function.
    """
    try:
        for i in range(3):
            logging.info(f"Thread {thread_id} working... {i}")
            time.sleep(1)
    except RuntimeError as e:
        logging.error(f"Thread {thread_id} error: {e}")


def start_threads(state: AppState) -> None:
    threads = []

    for i in range(3):
        t = threading.Thread(target=worker, args=(i, state))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()


# ---------------- CALCULATIONS ----------------
def calculate_average(numbers: List[float]) -> float:
    if not numbers:
        return 0.0

    if not all(isinstance(n, (int, float)) for n in numbers):
        raise TypeError("All elements must be numeric")

    return sum(numbers) / len(numbers)


def risky_division(a: float, b: float) -> Optional[float]:
    try:
        return a / b
    except ZeroDivisionError:
        logging.warning("Division by zero attempted.")
        return None


# ---------------- MAIN ----------------
def main() -> None:
    state = AppState()

    load_config("config.json", state)

    db = connect_database("localhost", 5432)
    if not db:
        logging.critical("Database connection failed. Exiting.")
        return

    u1 = User("Alice", 25)
    u2 = User("Bob", 17)
    u3 = User(None, 30)

    state.add_user(u1.to_dict())
    state.add_user(u2.to_dict())
    state.add_user(u3.to_dict())

    admin = Admin("Root", 40)
    admin.delete_user(state, u2)

    logging.info(process_users([u1, u2, u3]))

    write_to_file("output.txt", state.get_all_users())

    content = read_file("output.txt")
    if content:
        logging.info(content.upper())

    start_threads(state)

    nums = [1, 2, 3, 4, 5]
    logging.info(f"Average: {calculate_average(nums)}")

    logging.info(f"Division: {risky_division(10, 0)}")

    for i in range(5):
        logging.info(i)


if __name__ == "__main__":
    main()
