import os
import pymysql
CUR_DAY = '2020-06-14'  # last day of mock data
DB_CONFIG = {'host': os.environ.get('GMALL_DB_HOST', 'localhost'), 'port': int(os.environ.get('GMALL_DB_PORT', 3306)), 'database': 'gmall',
             'user': os.environ.get('GMALL_DB_USER', 'root'), 'password': os.environ.get('GMALL_DB_PASSWORD', ''), 'charset': 'utf8mb4'}
def query(sqL, params=()):
    conn = pymysql.connect(**DB_CONFIG)
    try:
        with conn.cursor() as cur:
            cur.execute(sqL, params)
            return list(cur.fetchall())
    finally:
        conn.close()
# echarts dataset format: first row is header, max is for y axis
def toChart(rows, header, name, chartType='bar', wIthMax=True):
    chart = {'type': chartType, 'name': name, 'data': [header] + list(rows)}
    if wIthMax:
        chart['max'] = max([0] + [r[1] for r in rows])
    return chart
# x / y list for horizontal sorted bar, small to large
def toSortBar(rows):
    rows = sorted(rows, key=lambda r: r[1])
    return {'xvalue': [r[1] for r in rows], 'yvalue': [r[0] for r in rows]}
