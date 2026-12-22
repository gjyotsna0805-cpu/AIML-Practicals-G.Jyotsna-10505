# Uncertain Reasoning using Confidence Factors

print("UNCERTAIN REASONING SYSTEM")

# Taking input from user
fever = input("Do you have fever? (yes/no): ").lower()
cough = input("Do you have cough? (yes/no): ").lower()
headache = input("Do you have headache? (yes/no): ").lower()

# Assigning confidence factors
confidence = 0

# Rule 1
if fever == "yes":
    confidence += 0.4

# Rule 2
if cough == "yes":
    confidence += 0.3

# Rule 3
if headache == "yes":
    confidence += 0.2

# Calculating final confidence
confidence = min(confidence, 1.0)

print("\n--- RESULT ---")
print("Confidence Factor:", confidence)
print("Probability Weight:", confidence * 100, "%")

# Decision based on confidence
if confidence >= 0.7:
    print("Outcome: High Confidence")
elif confidence >= 0.4:
    print("Outcome: Moderate Confidence")
else:
    print("Outcome: Low Confidence")