from gmall_db import connectDb, topTwoPerUser
conn = connectDb()
cur = conn.cursor()
# top 2 level-1 category of each user in last 30 days, used as feature for gender prediction
cur.execute('SELECT user_id, category1_name FROM ads_trade_user_sku_order_by_cate_30d')
IdCa = topTwoPerUser(cur.fetchall())
print(f'{len(IdCa):,} users, first 5: {IdCa[:5]}')
cur.executemany('INSERT INTO id_ca1_ca2 (id, ca1, ca2) VALUES (%s, %s, %s)', IdCa)
conn.commit()
cur.close()
conn.close()
