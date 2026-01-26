def risk_advice(prob, volatility):
    if prob > 0.75 and volatility < 2:
        return "Low risk: favorable conditions for short-term trade."
    elif prob > 0.6:
        return "Moderate risk: consider partial position or wait-and-watch."
    else:
        return "High risk: avoid trading or wait for confirmation."
