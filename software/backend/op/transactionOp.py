from op.db import query
TRADE_COLS = ['order_total_amount', 'order_count', 'order_user_count', 'order_refund_count', 'order_refund_user_count']
# 5 trade number in one bar chart, if many row take the one with largest amount
def getTradeComprehensIve(curDay, days):
    rows = query(f"SELECT {', '.join(TRADE_COLS)} FROM ads_trade_stats WHERE dt = %s AND recent_days = %s", (curDay, days))
    top = max(rows, key=lambda r: r[0])
    data = [['kind', 'count']] + [[c, v] for c, v in zip(TRADE_COLS, top)]
    return [{'type': 'bar', 'name': 'Tradecomprehensive', 'data': data, 'max': max(top)}]
# for map, front end not finish yet
def provInceStat(curDay, days, coL):
    rows = query(f'SELECT province_name, AVG({coL}) FROM ads_order_by_province WHERE dt = %s AND recent_days = %s GROUP BY province_name', (curDay, days))
    return [{'x': p, 'y': v} for p, v in rows]
def getOrderCount(curDay, days):
    return provInceStat(curDay, days, 'order_count')
def getOrderMoney(curDay, days):
    return provInceStat(curDay, days, 'order_total_amount')
