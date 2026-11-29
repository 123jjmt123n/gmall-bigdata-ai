from pathlib import Path
import json
import os
import numpy as np
import pymysql
BASE = Path(__file__).resolve().parent
conn = pymysql.connect(host=os.environ.get('GMALL_DB_HOST', 'localhost'), port=int(os.environ.get('GMALL_DB_PORT', 3306)), database='gmall',
                       user=os.environ.get('GMALL_DB_USER', 'root'), password=os.environ.get('GMALL_DB_PASSWORD', ''), charset='utf8mb4')
cur = conn.cursor()
# res.txt is written by regresive.py, same row order as Advertising.csv
pred = json.loads((BASE / 'res.txt').read_text())
userIds = np.genfromtxt(BASE / 'Advertising.csv', delimiter=',')[:, 0].astype(int)
assert len(pred) == len(userIds)
cur.executemany('UPDATE user_liucun SET liucun_predict = %s WHERE user_id = %s', [(float(p), str(u)) for p, u in zip(pred, userIds)])
conn.commit()
print(f'{len(pred):,} users updated')
cur.close()
conn.close()
