from gmall_db import connectDb, topTwoPerUser
conn = connectDb()
cur = conn.cursor()
# top 2 brand (tm) of each user in last 30 days, used as feature for gender prediction
cur.execute('SELECT user_id, tm_name FROM ads_trade_user_sku_order_by_tm_30d')
IdTm = topTwoPerUser(cur.fetchall())
print(f'{len(IdTm):,} users, first 5: {IdTm[:5]}')
cur.executemany('INSERT INTO id_tm1_tm2 (id, tm1, tm2) VALUES (%s, %s, %s)', IdTm)
conn.commit()
cur.close()
conn.close()
