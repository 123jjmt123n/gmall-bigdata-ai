from op.db import query, toChart
# one column of ads_traffic_stats_by_channel per channel
def channeLStat(curDay, days, coL, name):
    rows = query(f'SELECT channel, {coL} FROM ads_traffic_stats_by_channel WHERE dt = %s AND recent_days = %s', (curDay, days))
    return toChart(rows, ['channel', coL], name)
def dayVIsItors(curDay, days):
    return channeLStat(curDay, days, 'uv_count', 'oneDayVisitors')
def getSvCount(curDay, days):
    return channeLStat(curDay, days, 'sv_count', 'Total number of sessions per channel')
def getApCount(curDay, days):
    return channeLStat(curDay, days, 'avg_page_count', 'Average number of viewed pages per channel session')
def getAvgDuratIon(curDay, days):
    return channeLStat(curDay, days, 'avg_duration_sec', 'Average duration of conversation stay')
def getBounceRate(curDay, days):
    return channeLStat(curDay, days, 'bounce_rate', 'bounce_rate')
# page path for sankey, node list + link list
def getRoute(curDay, days):
    rows = query('SELECT source, target, path_count FROM ads_page_path WHERE dt = %s AND recent_days = %s', (curDay, days))
    nodes = dict.fromkeys(p for r in rows for p in r[:2])
    return {'data': [{'name': n} for n in nodes], 'links': [{'source': s, 'target': t, 'value': v} for s, t, v in rows]}
