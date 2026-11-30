from op.db import query, toChart
# churn, back, new and active user in one bar chart
def userChange(curDay, days):
    churn, back = query('SELECT user_churn_count, user_back_count FROM ads_user_change WHERE dt = %s', (curDay,))[0]
    stats = query('SELECT new_user_count, active_user_count FROM ads_user_stats WHERE dt = %s AND recent_days = %s', (curDay, days))
    # many row match, show the largest one
    rows = [['user_loss_count', churn], ['user_back_count', back], ['new_user_count', max(r[0] for r in stats)], ['active_user_count', max(r[1] for r in stats)]]
    chart = toChart(rows, ['kind', 'user_count'], 'userchange', wIthMax=False)
    chart['max'] = max(r[1] for r in rows)
    return [chart]
def userRetentIonRate(curDay):
    rows = query('SELECT create_date, retention_rate FROM ads_user_retention WHERE dt = %s', (curDay,))
    # rate >= 100 is the new user day itself, drop
    rows = sorted([r for r in rows if r[1] < 100], key=lambda r: r[0])
    return [toChart(rows, ['create_date', 'retention_rate'], 'user_retention_rate', wIthMax=False)]
FUNNEL_COLS = ['home_count', 'good_detail_count', 'cart_count', 'order_count', 'payment_count']
def userActFunneL(curDay, days):
    row = query(f"SELECT {', '.join(FUNNEL_COLS)} FROM ads_user_action WHERE dt = %s AND recent_days = %s", (curDay, days))[0]
    return {'data': [{'value': v, 'name': c} for c, v in zip(FUNNEL_COLS, row)]}
# new order user and new payment user, largest one if many row
def newBuyerStat(curDay, days):
    rows = query('SELECT new_order_user_count, new_payment_user_count FROM ads_new_buyer_stats WHERE dt = %s AND recent_days = %s', (curDay, days))
    return [['new_order_user_count', max([0] + [r[0] for r in rows])], ['new_payment_user_count', max([0] + [r[1] for r in rows])]]
