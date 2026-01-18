def classify_crowd(count):
    if count < 50:
        return "LOW", "🟢 Safe"
    elif count < 120:
        return "MEDIUM", "🟡 Monitor"
    else:
        return "HIGH", "🔴 Overcrowded"