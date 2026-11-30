from op.db import query, toChart, toSortBar
# brand may appear many times, keep the largest value
def maxPerName(rows):
    best = {}
    for name, vaLue in rows:
        if name not in best or vaLue > best[name]:
            best[name] = vaLue
    return [[k, v] for k, v in best.items()]
def getRepeatRate(curDay, days):
    rows = query('SELECT tm_name, order_repeat_rate FROM ads_repeat_purchase_by_tm WHERE dt = %s AND recent_days = %s', (curDay, days))
    return [toChart(maxPerName(rows), ['brand', 'repeat_rate'], 'Repeat Rate of Brands')]
def getBrandOrders(curDay, days):
    rows = query('SELECT tm_name, order_count FROM ads_trade_stats_by_tm WHERE dt = %s AND recent_days = %s', (curDay, days))
    return toChart(maxPerName(rows), ['brand', 'count'], 'Number of orders per brand')
def getBrandPeopLe(curDay, days):
    rows = query('SELECT tm_name, order_user_count FROM ads_trade_stats_by_tm WHERE dt = %s AND recent_days = %s', (curDay, days))
    return toChart(rows, ['brand', 'count'], 'Number of people per brand')
# category table has null row for total, drop it
def kIndStat(curDay, days, coL, name):
    rows = query(f'SELECT category1_name, {coL} FROM ads_trade_stats_by_cate WHERE dt = %s AND recent_days = %s', (curDay, days))
    return toChart([r for r in rows if r[0] is not None and r[1] is not None], ['kind', 'count'], name)
def getKIndOrders(curDay, days):
    return kIndStat(curDay, days, 'order_count', 'Number of orders for various goods')
def getKIndPeopLe(curDay, days):
    return kIndStat(curDay, days, 'order_user_count', 'Number of people for various goods')
# top 3 sku in cart for every category, one chart per category
def getTopShoppIngCart(curDay):
    rows = query('SELECT sku_name, cart_num, category1_name FROM ads_sku_cart_num_top3_by_cate WHERE dt = %s', (curDay,))
    byKInd = {}
    for sku, num, kInd in rows:
        byKInd.setdefault(kInd, []).append([sku, num])
    return [toSortBar(v) for v in byKInd.values()]
def getTopBrandRefund(curDay, days):
    return toSortBar(query('SELECT tm_name, order_refund_count FROM ads_trade_stats_by_tm_top10 WHERE dt = %s AND recent_days = %s', (curDay, days)))
def getTopKIndRefund(curDay, days):
    rows = query('SELECT category1_name, order_refund_count FROM ads_trade_stats_top10_by_cate WHERE dt = %s AND recent_days = %s', (curDay, days))
    return toSortBar([r for r in rows if r[1] > 0])
