import os
from collections import Counter, defaultdict
import pymysql
# connection info come from env var, do not put password in code
DB_CONFIG = {'host': os.environ.get('GMALL_DB_HOST', 'localhost'), 'port': int(os.environ.get('GMALL_DB_PORT', 3306)), 'database': 'gmall',
             'user': os.environ.get('GMALL_DB_USER', 'root'), 'password': os.environ.get('GMALL_DB_PASSWORD', ''), 'charset': 'utf8mb4'}
def connectDb():
    return pymysql.connect(**DB_CONFIG)
# rows is (user_id, name), return [user_id, most bought, 2nd most bought] per user, 'null' when user has less than 2
def topTwoPerUser(rows):
    counts = defaultdict(Counter)
    for userId, name in rows:
        counts[int(userId)][name] += 1
    out = []
    for userId in sorted(counts):
        top = [name for name, _ in counts[userId].most_common(2)] + ['null', 'null']
        out.append([userId, top[0], top[1]])
    return out
