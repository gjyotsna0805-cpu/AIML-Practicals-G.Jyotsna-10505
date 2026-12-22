# Weather Prediction using Probabilistic Model

print("WEATHER PREDICTION SYSTEM")

# Taking input from user
temperature = float(input("Enter temperature (°C): "))
humidity = float(input("Enter humidity (%): "))

# Calculating probabilities based on observations

if temperature > 30 and humidity < 50:
    sunny = 0.80
    cloudy = 0.15
    rainy = 0.05

elif humidity > 70:
    sunny = 0.10
    cloudy = 0.25
    rainy = 0.65

elif temperature < 20:
    sunny = 0.20
    cloudy = 0.60
    rainy = 0.20

else:
    sunny = 0.40
    cloudy = 0.40
    rainy = 0.20

# Displaying probabilities
print("\n--- WEATHER PROBABILITIES ---")
print("Sunny Probability:", sunny * 100, "%")
print("Cloudy Probability:", cloudy * 100, "%")
print("Rainy Probability:", rainy * 100, "%")

# Predicting weather
if sunny >= cloudy and sunny >= rainy:
    print("\nPredicted Weather: Sunny")

elif cloudy >= sunny and cloudy >= rainy:
    print("\nPredicted Weather: Cloudy")

else:
    print("\nPredicted Weather: Rainy")