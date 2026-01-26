def ai_chatbot(question, context):
    """
    question: user query (string)
    context: dictionary with prediction details
    """

    q = question.lower()

    prob = context.get("prob", None)
    volatility = context.get("volatility", None)
    prediction = context.get("prediction", None)

    if "confidence" in q:
        return f"The model confidence is {prob:.2%}, which reflects how certain the model is about the prediction."

    if "volatility" in q:
        return f"Volatility is {volatility:.2f}%. Higher volatility means the stock price is unstable."

    if "why" in q or "reason" in q:
        return "The prediction is based on price movement, volatility, volume, and historical patterns learned by the model."

    if "up" in q or "down" in q:
        direction = "UP" if prediction == 1 else "DOWN or STABLE"
        return f"The model predicts the stock will move {direction} in the next trading session."

    if "should i buy" in q or "invest" in q:
        return "This app provides analytical insights, not financial advice. Always combine predictions with your own research."

    if "what does this app do" in q:
        return "This app predicts short-term stock movement using machine learning and provides AI-based explanations."

    return (
        "I can help explain predictions, confidence, volatility, and how the model works. "
        "Try asking: 'Why is the confidence high?' or 'What is volatility?'"
    )
