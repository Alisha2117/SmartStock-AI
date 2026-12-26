import numpy as np
from sklearn.ensemble import RandomForestRegressor

def features(a, t, month):
    return np.column_stack([a[:,t-1], a[:,t-2], a[:,t-3:t].mean(1),
                            a[:,t-12:t].mean(1), a[:,t-12], np.full(len(a), month)])

def forecast(units):
    a = units.to_numpy()
    n = a.shape[1]
    def x(t):
        return features(a, t, (units.columns[0] + t).month)
    def fit(end):
        model = RandomForestRegressor(n_estimators=80, max_depth=5,
                                      min_samples_leaf=15, max_features=0.7, random_state=91)
        return model.fit(np.vstack([x(t) for t in range(12,end)]),
                         a[:,12:end].T.ravel())
    model = fit(n-6)
    errors = []
    for t in range(n-6,n):
        errors.append(np.abs(np.vstack([model.predict(x(t)), x(t)[:,3]]) - a[:,t]))
    forest, baseline = np.mean(errors, axis=(0,2))
    return (fit(n).predict(x(n)) if forest < baseline else x(n)[:,3]), forest, baseline
