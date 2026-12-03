import mysql.connector
import os

def conectar_bd():
    conexion = mysql.connector.connect(
        host = "localhost",
        user = "root",
        port=int(os.getenv("DB_PORT", 3307)),
        password = "",
        database = "hoja_vida"
    )
    
    return conexion