import pymysql
conn=pymysql.connect(host='localhost', 
                     user='arjun',
                       password='root')
print('connected')
cur=conn.cursor()
cur.execute('use day1')
cur.execute('select * from schooling ')
tables=cur.fetchall()
for x in tables:
    print(x)