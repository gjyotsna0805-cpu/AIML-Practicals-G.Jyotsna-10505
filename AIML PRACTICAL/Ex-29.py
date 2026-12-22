from sklearn.metrics import confusion_matrix, accuracy_score

# Actual and predicted values
actual = [1, 1, 0, 0, 1, 0]
predicted = [1, 0, 0, 0, 1, 1]

# Confusion Matrix
cm = confusion_matrix(actual, predicted)
print("Confusion Matrix:\n", cm)

# Calculate accuracy
accuracy = accuracy_score(actual, predicted)

print("Accuracy:", accuracy * 100, "%")