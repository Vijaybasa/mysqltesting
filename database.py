import pymysql
from fastapi import HTTPException


def get_connection(host: str, port: int, user: str, password: str, database: str):
    try:
        connection = pymysql.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=database
        )
        connection.close()
        return {
            "status": "success",
            "msg": "Connected to MySQL"
        }

    except pymysql.err.OperationalError as e:
        code, msg = e.args
        if code == 1045:
            raise HTTPException(status_code=401, detail="Invalid Username or password")
        elif code == 1049:
            raise HTTPException(status_code=404, detail="DB does not exist")
        elif code == 2003:
            raise HTTPException(status_code=503, detail="Cannot connect MySQL server (port/host issue)")
        else:
            raise HTTPException(status_code=500, detail=f"MySQL Error: {msg}")


def fetch_records(host: str, port: int, user: str, password: str, database: str, query: str):
    try:
        connection = pymysql.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=database,
            cursorclass=pymysql.cursors.DictCursor
        )
        with connection.cursor() as cursor:
            cursor.execute(query)
            records = cursor.fetchall()
        connection.close()
        return {
            "status": "success",
            "rows": records
        }

    except pymysql.err.OperationalError as e:
        code, msg = e.args
        if code == 1045:
            raise HTTPException(status_code=401, detail="Invalid Username or password")
        elif code == 1049:
            raise HTTPException(status_code=404, detail="DB does not exist")
        elif code == 2003:
            raise HTTPException(status_code=503, detail="Cannot connect MySQL server (port/host issue)")
        else:
            raise HTTPException(status_code=500, detail=f"MySQL Error: {msg}")

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Query error: {str(e)}")


# Example of dynamic insert (commented for now)
# def insert_record(host: str, port: int, user: str, password: str, database: str, table: str, data: dict):
#     try:
#         connection = pymysql.connect(
#             host=host,
#             port=port,
#             user=user,
#             password=password,
#             database=database,
#             cursorclass=pymysql.cursors.DictCursor
#         )
#         with connection.cursor() as cursor:
#             # Build dynamic query from dictionary keys/values
#             columns = ", ".join(data.keys())
#             placeholders = ", ".join(["%s"] * len(data))
#             sql = f"INSERT INTO {table} ({columns}) VALUES ({placeholders})"
#             cursor.execute(sql, tuple(data.values()))
#             connection.commit()
#
#         connection.close()
#         return {
#             "status": "success",
#             "msg": f"Record inserted into {table}"
#         }
#
#     except pymysql.err.OperationalError as e:
#         code, msg = e.args
#         if code == 1045:
#             raise HTTPException(status_code=401, detail="Invalid Username or password")
#         elif code == 1049:
#             raise HTTPException(status_code=404, detail="DB does not exist")
#         elif code == 2003:
#             raise HTTPException(status_code=503, detail="Cannot connect MySQL server (port/host issue)")
#         else:
#             raise HTTPException(status_code=500, detail=f"MySQL Error: {msg}")
#
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Insert error: {str(e)}")


def insert_record(host: str, port: int, user: str, password: str, database: str, query: str):
    try:
        connection = pymysql.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=database
        )
        with connection.cursor() as cursor:
            cursor.execute(query)
            inserted_id = cursor.lastrowid
            connection.commit()

        connection.close()
        return {
            "status": "success",
            "msg": "Record inserted successfully",
            "id" : inserted_id 
        }

    except pymysql.err.OperationalError as e:
        code, msg = e.args
        if code == 1045:
            raise HTTPException(status_code=401, detail="Invalid Username or Password")
        elif code == 1049:
            raise HTTPException(status_code=404, detail="Database does not exist")
        elif code == 2003:
            raise HTTPException(status_code=503, detail="Cannot connect MySQL server (port/host issue)")
        else:
            raise HTTPException(status_code=500, detail=f"MySQL Error: {msg}")

    except pymysql.err.ProgrammingError as e:
        raise HTTPException(status_code=400, detail=f"MySQL Programming Error: {str(e)}")

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Insert error: {str(e)}")
    


def update_record(host: str, port: int, user: str, password: str, database: str, query: str):
    try:
        connection = pymysql.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=database
        )
        with connection.cursor() as cursor:
            affected_rows = cursor.execute(query)
            connection.commit()

        connection.close()

        return {
            "status": "success",
            "msg": f"{affected_rows} row(s) updated"
        }

    except pymysql.err.OperationalError as e:
        code, msg = e.args
        if code == 1045:
            raise HTTPException(status_code=401, detail="Invalid Username or Password")
        elif code == 1049:
            raise HTTPException(status_code=404, detail="Database does not exist")
        elif code == 2003:
            raise HTTPException(status_code=503, detail="Cannot connect MySQL server (port/host issue)")
        else:
            raise HTTPException(status_code=500, detail=f"MySQL Error: {msg}")

    except pymysql.err.ProgrammingError as e:
        raise HTTPException(status_code=400, detail=f"MySQL Programming Error: {str(e)}")

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Update error: {str(e)}")


def delete_record(host: str, port: int, user: str, password: str, database: str, query: str):
    try:
        connection = pymysql.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=database
        )
        with connection.cursor() as cursor:
            affected_rows = cursor.execute(query)
            connection.commit()

        connection.close()

        return {
            "status": "success",
            "msg": f"{affected_rows} row(s) deleted"
        }

    except pymysql.err.OperationalError as e:
        code, msg = e.args
        if code == 1045:
            raise HTTPException(status_code=401, detail="Invalid Username or Password")
        elif code == 1049:
            raise HTTPException(status_code=404, detail="Database does not exist")
        elif code == 2003:
            raise HTTPException(status_code=503, detail="Cannot connect MySQL server (port/host issue)")
        else:
            raise HTTPException(status_code=500, detail=f"MySQL Error: {msg}")

    except pymysql.err.ProgrammingError as e:
        raise HTTPException(status_code=400, detail=f"MySQL Programming Error: {str(e)}")

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Delete error: {str(e)}")
