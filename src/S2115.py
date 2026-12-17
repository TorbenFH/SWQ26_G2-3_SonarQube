import os
from mysql.connector import connection


# TNKR: Ohne Passwort keine Verbindung aufbauen.
def connect_db():
    password = os.getenv('DB_PASSWORD')
    if not password:
        raise ValueError("DB_PASSWORD fehlt")
    return connection.MySQLConnection(host='localhost', user='sonarsource', password=password)


class MyClass(object):
    def __init__(self):
        self.message = 'Hello'


def myfunc(param):
    if param is not None:
        print(param.test())


if __name__ == "__main__":
    db = connect_db()
    db.close()
