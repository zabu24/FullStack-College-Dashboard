
import sqlite3
import random
import mysql.connector
import mysql.connector.cursor

db = mysql.connector.connect(
        host="amz-integration-phase2.crso3uorc9sy.us-east-1.rds.amazonaws.com",
        user="admin",
        passwd="amzamzamz",
        database="university",
        autocommit=True,
    )
cursor=db.cursor()

create_table_query= """CREATE TABLE `pre_app` (
    `userid` int NOT NULL AUTO_INCREMENT, `email` varchar(50) NOT NULL, `username` varchar(50) NOT NULL, `password` varchar(50) NOT NULL, `role` enum(
        'applicant', 'admin', 'reviewer', 'user', 'gs', 'chair'
    ) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL DEFAULT 'user', PRIMARY KEY (`userid`, `email`)
) ENGINE = InnoDB AUTO_INCREMENT = 13 DEFAULT CHARSET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci
"""

cursor.execute(create_table_query)
db.commit()

cursor.close()
db.close()
