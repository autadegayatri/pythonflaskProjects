
import mysql.connector

def getcon():
    
    conn=mysql.connector.connect(
        user="root",
        password="root",
        host="localhost",
        database="studentAdmission",
        port="3306"
    )
    if conn.is_connected():
        print('DB connected successfully')
    return conn

if __name__ == "__main__":
    getcon()

