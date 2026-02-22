from flask import Flask
import pymysql   

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, World!"  

@app.route('/insert_data')
def insert_data():
    connection = pymysql.connect(
        host='mysql_container',
        user='root',
        password='rootpassword',
        database='mydatabase'
    )

    cursor = connection.cursor()
    insert_data= "INSERT INTO users (city, temperature) VALUES (%s, %s)"
    data = ("New York", 25.5)
    cursor.execute(insert_data, data)
    connection.commit() 
    cursor.close()
    connection.close()      

    return "Data inserted into MySQL database!"
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
