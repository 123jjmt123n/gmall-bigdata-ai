from pathlib import Path
import json
import numpy as np
BASE = Path(__file__).resolve().parent
EPOCH = 100
LR = 1e-12  # feature is order amount, very large, so lr must be very small
# column: user_id, total amount, order count, retention rate
data = np.genfromtxt(BASE / 'Advertising.csv', delimiter=',')
X, y = data[:, 1:3], data[:, 3]
def predIct(b, k, X):
    return X @ k + b
def computeLoss(b, k, X, y):
    return np.mean((y - predIct(b, k, X)) ** 2) / 2
# full batch gradient descent
def gradIentDescent(X, y, Lr, epoch, k, b):
    for _ in range(epoch):
        dz = predIct(b, k, X) - y
        k = k - Lr * X.T @ dz / len(X)
        b = b - Lr * dz.mean()
    return k, b
b, k = 0.0, np.zeros(X.shape[1])
print(f'Start b = {b}, k = {k}, loss = {computeLoss(b, k, X, y)}')
k, b = gradIentDescent(X, y, LR, EPOCH, k, b)
print(f'After {EPOCH} epochs: b = {b}, k = {k}, loss = {computeLoss(b, k, X, y)}')
(BASE / 'res.txt').write_text(json.dumps(predIct(b, k, X).tolist()))
