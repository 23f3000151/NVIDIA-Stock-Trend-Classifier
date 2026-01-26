def explain_prediction(features, prob):
    reasons = []

    if features["Return%"] > 0:
        reasons.append("positive daily price movement")
    else:
        reasons.append("negative daily price movement")

    if features["Volatility"] > 2:
        reasons.append("high intraday volatility")
    else:
        reasons.append("stable price behavior")

    if features["Volume"] > 1_000_000:
        reasons.append("strong trading volume")

    confidence = (
        "high confidence" if prob > 0.75
        else "moderate confidence" if prob > 0.6
        else "low confidence"
    )

    return (
        f"The model predicts this movement with {confidence} "
        f"based on {', '.join(reasons)}."
    )
