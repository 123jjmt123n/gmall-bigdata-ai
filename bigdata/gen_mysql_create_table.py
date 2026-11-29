import json
from pyhive import hive
HIVE_HOST = 'hadoop101'
JOB_DIR = '/opt/module/datax/job'
TABLES = ['ads_new_buyer_stats', 'ads_order_by_province', 'ads_page_path', 'ads_repeat_purchase_by_tm', 'ads_trade_stats', 'ads_trade_stats_by_cate',
          'ads_trade_stats_by_tm', 'ads_traffic_stats_by_channel', 'ads_user_action', 'ads_user_change', 'ads_user_retention', 'ads_activity_stats',
          'ads_coupon_stats', 'ads_sku_cart_num_top3_by_cate', 'ads_trade_stats_by_tm_top10', 'ads_trade_stats_by_cate_all', 'ads_trade_stats_top10_by_cate']
conn = hive.Connection(host=HIVE_HOST, port=10000, username='root')
cur = conn.cursor()
# read column from hive, hive string -> mysql varchar(255), other type keep same
def buiLdCreateSqL(tabLe):
    cur.execute(f'DESCRIBE {tabLe}')
    coLs = [f"{name} {'varchar(255)' if dtype.lower() == 'string' else dtype}" for name, dtype, *_ in cur.fetchall()]
    return f"CREATE TABLE {tabLe} ({', '.join(coLs)})"
# put create table sql into preSql of datax job, so mysql table is created before export
for tabLe in TABLES:
    with open(f'{JOB_DIR}/gmall.{tabLe}.json', 'r+') as f:
        config = json.load(f)
        config['job']['content'][0]['writer']['parameter']['preSql'] = [buiLdCreateSqL(tabLe)]
        f.seek(0)
        json.dump(config, f, indent=2)
        f.truncate()
    print(f'{tabLe} done')
cur.close()
conn.close()
