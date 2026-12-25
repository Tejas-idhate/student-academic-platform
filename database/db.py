import threading


class Database:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance.students = {}
        return cls._instance

    def add_student(self, student):
        self.students[student["id"]] = student

    def get_students(self):
        return list(self.students.values())


db = Database()
