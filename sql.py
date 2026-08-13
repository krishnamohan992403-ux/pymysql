# pip
# mysql-connector-python

import mysql.connector

connector = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Himalayan@991",
    database="stark_db"
)

if connector.is_connected():
    print("connected")

cursor = connector.cursor()

# cursor.execute("select * from employee")
# rows = cursor.fetchall()
# print(rows)

# for i in rows:
    # print(i)


# cursor.execute("select location,count(*) from employee group by location")
# result = cursor.fetchall()
# print(cursor.column_names)
# new ={}
# for i in result :
#     new[i[0]]= i[1]
# print(new)
cursor.execute("select distinct location from employee")
rows = cursor.fetchall()
print([i[0]for i in rows])