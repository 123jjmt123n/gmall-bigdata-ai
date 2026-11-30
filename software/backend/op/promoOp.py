from op.db import query, toChart
# reduce rate of every activity
def getActIvItyRate(curDay):
    rows = query('SELECT activity_name, reduce_rate FROM ads_activity_stats WHERE dt = %s', (curDay,))
    return [toChart(rows, ['activity_name', 'reduce_rate'], 'activity reduce rate')]
# reduce rate of every coupon, only show > 0.1
def getCouponRate(curDay):
    rows = query('SELECT coupon_name, reduce_rate FROM ads_coupon_stats WHERE dt = %s', (curDay,))
    return [toChart([r for r in rows if r[1] > 0.1], ['coupon_name', 'reduce_rate'], 'coupon reduce rate')]
