from sklearn.metrics import precision_score, recall_score, f1_score

# Income and Credit Score
data = [
    [50000, 750],
    [20000, 500],
    [60000, 800],
    [25000, 550],
    [45000, 700],
    [15000, 400]
]

actual = [1, 0, 1, 0, 1, 0]
predicted = []

# Rule-based classification
for income, score in data:
    if income >= 30000 and score >= 650:
        predicted.append(1)  # Approved
    else:
        predicted.append(0)  # Rejected

print("Predictions:", predicted)
print("Precision:", precision_score(actual, predicted))
print("Recall:", recall_score(actual, predicted))
print("F1 Score:", f1_score(actual, predicted))