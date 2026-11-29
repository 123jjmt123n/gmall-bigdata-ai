import math
import random
import pandas as pd
from gmall_db import connectDb
FEATURES = ['id', 'total', 'tm1', 'tm2', 'ca1', 'ca2']
WRITE_BACK = False  # True = save prediction to id_all_predict
class NaiveBayes:
    def __init__(self, dataDf, Lambda=0):
        self.X = dataDf.iloc[:, :-1]
        self.y = dataDf.iloc[:, -1]
        self.LabeLs = set(self.y)
        self.Lambda = Lambda  # smoothing, 0 = no smoothing
        self.condProb = {}  # label -> feature -> value -> p(value | label)
        self.prIor = {}
    def traIn(self):
        for LabeL in self.LabeLs:
            sub = self.X[self.y == LabeL]
            self.condProb[LabeL] = {coL: {v: round(((sub[coL] == v).sum() + self.Lambda) / (len(sub) + self.X[coL].nunique(dropna=False)), 2)
                                          for v in self.X[coL].unique()} for coL in self.X.columns}
            self.prIor[LabeL] = ((self.y == LabeL).sum() + self.Lambda) / (len(self.y) + len(self.LabeLs) * self.Lambda)
    def predIct(self, x):
        # if no label get prob > 0, just guess
        best, bestProb = random.choice(['M', 'F']), 0
        for LabeL, featureProb in self.condProb.items():
            # value not seen in training is skipped
            prob = math.prod(featureProb[coL][v] for coL, v in zip(self.X.columns, x) if v in featureProb[coL]) * self.prIor[LabeL]
            if prob > bestProb:
                best, bestProb = LabeL, prob
        return best
conn = connectDb()
cur = conn.cursor()
cur.execute('SELECT * FROM id_all')
# id_all column is (id, gender, tm1, tm2, ca1, ca2, total), swap gender to last so it is the label
rows = [[r[0], r[6], *r[2:6], r[1]] for r in cur.fetchall()]
trainDf = pd.DataFrame([r for r in rows if r[-1] is not None], columns=FEATURES + ['gender'])
nb = NaiveBayes(trainDf)
nb.traIn()
mIssIng = [r for r in rows if r[-1] is None]
for r in mIssIng:
    r[-1] = nb.predIct(r[:-1])
print(f'{len(trainDf):,} users with gender, {len(mIssIng):,} predicted')
print(pd.DataFrame(rows, columns=FEATURES + ['gender'])['gender'].value_counts())
if WRITE_BACK:
    cur.executemany('INSERT INTO id_all_predict (id, total, tm1, tm2, ca1, ca2, gender) VALUES (%s, %s, %s, %s, %s, %s, %s)', rows)
    conn.commit()
cur.close()
conn.close()
