from sklearn.naive_bayes import GaussianNB

# Dataset
X = [[20, 80], [25, 70], [30, 60],
     [35, 50], [40, 40], [45, 30]]

y = ['Yes', 'Yes', 'Yes', 'No', 'No', 'No']

# Create classifier
model = GaussianNB()
model.fit(X, y)

# Prediction
test = [[28, 65]]
prediction = model.predict(test)

print("Prediction:", prediction[0])
print("Probabilities:", model.predict_proba(test))