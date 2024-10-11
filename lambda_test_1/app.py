import datetime as dt
import pymysql
import pymysql.cursors as cursors


ENDPOINT="database-test1.cluster-c4vjit5tjrgm.ap-northeast-1.rds.amazonaws.com"
PORT=3306
USER="admin"
PASSWORD='aspit2006'
DBNAME='aspitdbtest1'


def handler(event, context):
    try:
        print(f"event: {event}")
        print(f"context: {context}")
        with pymysql.connect(host=ENDPOINT, user='admin', password=PASSWORD, database=DBNAME) as conn:
            cur = conn.cursor(cursors.DictCursor)
            cur.execute("""SELECT * FROM t_details WHERE username = %s""", event['Username'])
            query_results = cur.fetchall()
            
            details: dict = {}

            for i in range(0, len(query_results)):
                details[str(i)] = datetime_to_string(query_results[i])

            return {
                'statusCode': 200,
                'message': 'success',
                'body': {
                    'details': details,
                },
            }
    except Exception as e:
        print("Database connection failed due to {}".format(e))
        return {
            'statusCode': 500,
            'message': "Database connection failed due to {}".format(e),
        }


def datetime_to_string(record: dict) -> dict:
    for key, value in record.items():
        if type(value) == dt.datetime:
            record[key] = value.strftime('%Y-%m-%d %H:%M:%S')
    return record


if __name__ == '__main__':
    print(handler({"Username": "test-user"}, ''))
