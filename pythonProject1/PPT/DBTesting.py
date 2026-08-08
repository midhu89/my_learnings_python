import pyodbc

sql = 'exec top_purchase'

def top_purchase(sql,cursor):
        cursor.execute(sql)
        result = cursor.rowcount
        return result




def main():
        conn_sting = (r'Driver={SQL Server};'
                      r'SERVER=.\midhun;'
                      r'database=midhun;'
                      r'trusted_connection =Yes')
        conn = pyodbc.connect(conn_sting)
        cursor = conn.cursor()
        if top_purchase(sql,cursor):
                print("Average is present")
        else:
                print("Average is not present")

if __name__ == '__main__':
        main()

