import mysql.connector

def get_database_connection():

    connection = mysql.connector.connect(

        host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user = "z3q6USaMKo2wduk.root",
        password = "28yLvCuvZfrrhwoz",
        database = "student_task_manager",
        port = 4000
    )

    return connection