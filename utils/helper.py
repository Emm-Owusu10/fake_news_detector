def format_output(ai_response):

    lines = ai_response.split("\n")

    prediction = lines[0].replace("Prediction:", "").strip()
    explanation = lines[1].replace("Explanation:", "").strip()

    return prediction, explanation