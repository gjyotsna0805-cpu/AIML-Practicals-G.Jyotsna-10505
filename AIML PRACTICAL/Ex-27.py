from sklearn.tree import DecisionTreeClassifier

# Dataset: [Attendance, Internal Marks]
X = [[90, 85], [80, 75], [70, 60],
     [50, 30], [40, 25], [60, 45]]

y = ['Pass', 'Pass', 'Pass', 'Fail', 'Fail', 'Fail']

# Train model
model = DecisionTreeClassifier()
model.fit(X, y)

# Predict performance
attendance = int(input("Enter attendance: "))
marks = int(input("Enter internal marks: "))

result = model.predict([[attendance, marks]])

print("Exam Result:", result[0])