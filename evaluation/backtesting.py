def backtest(predictions, actual):
    accuracy = (predictions == actual).mean()
    return accuracy
