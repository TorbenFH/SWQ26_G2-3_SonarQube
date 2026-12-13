from mysql.connector import connection
import os
password = os.getenv('DB_PASSWORD')
connection.MySQLConnection(host='localhost', user='sonarsource', password)  


class MyClass(object):
    def __init__(self):
        self.message = 'Hello'
    



def myfunc(param):
    print(param.test())  


#adding something for commit
