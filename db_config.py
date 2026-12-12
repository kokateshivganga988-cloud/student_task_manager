import mysql.connector

#Database Connection Details 
def get_database_connection():

    connection=mysql.connector.connect (

    host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
    user="qEzu7cyzKphZ7wQ.root",
    password="1tR68yP4Oy1l1WaT",
    database="student_task_manager",
    port="4000"
)
    return connection

    

