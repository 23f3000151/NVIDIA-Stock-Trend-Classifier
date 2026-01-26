from sklearn.calibration import CalibratedClassifierCV

def calibrate(model, X, y):
    calibrated = CalibratedClassifierCV(model, method="sigmoid")
    calibrated.fit(X, y)
    return calibrated
