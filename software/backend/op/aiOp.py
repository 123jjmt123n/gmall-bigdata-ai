from op.db import query
SHOW_USERS = ['1', '5', '10', '11', '13']
INFO_COLS = ['gender', 'gender_predict', 'login_name', 'nick_name', 'name', 'phone_num', 'email', 'user_level']
BIAS_COLS = ['bias1', 'bias2', 'bias3', 'bias4']
KINDS = ['cosmetics', 'Household appliances', 'mobile phone', 'Food and beverage,health food']
# user portrait from ai part: info table, buy propensity bar, emotion and churn pie
def userPortraIt():
    out = []
    for userId in SHOW_USERS:
        row = query(f"SELECT {', '.join(INFO_COLS + BIAS_COLS)}, emotion, lose_probability FROM user_portrait WHERE user_id = %s", (userId,))[0]
        InfoVaL, bIas, (emotIon, Lose) = row[:8], row[8:12], row[12:]
        tabLe = [{'name': userId, 'attribute': INFO_COLS[0], 'value': InfoVaL[0]}] + [{'attribute': c, 'value': v} for c, v in zip(INFO_COLS[1:], InfoVaL[1:])]
        bar = {'type': 'bar', 'name': 'Propensity to purchase items', 'max': 1, 'data': [['kind', 'Purchase probability']] + [[k, b] for k, b in zip(KINDS, bIas)]}
        out.append({'piedata1': [{'value': emotIon, 'name': 'emtion'}, {'value': 1 - emotIon, 'name': 'other'}],
                    'piedata2': [{'value': Lose, 'name': 'lose_probability'}, {'value': 1 - Lose, 'name': 'other'}], 'tabledata': tabLe, 'bardata': bar})
    return out
