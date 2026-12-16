import numpy as np
import matplotlib.pyplot as plt

# House area in 1000 square feet
X = np.array([0.5, 0.7, 0.9, 1.1, 1.3,
              1.5, 1.6, 1.8, 2.0, 2.2])

# House price in lakh rupees
y = np.array([25, 35, 45, 55, 65,
              75, 80, 90, 100, 110])

w = 0
b = 0

learning_rate = 0.05
epochs = 2000

n = len(X)
for i in range(epochs):

    # Calculate predictions
    y_pred = w * X + b

    # Calculate Mean Squared Error
    mse = np.mean((y - y_pred) ** 2)

    # Calculate gradients
    dw = (2/n) * np.sum((y_pred - y) * X)
    db = (2/n) * np.sum(y_pred - y)

    # Update parameters
    w = w - learning_rate * dw
    b = b - learning_rate * db

    if i % 200 == 0:
        print(f"Epoch {i}, MSE: {mse:.4f}")

print("Final weight:", w)
print("Final bias:", b)

# Predict price for a 1.7 thousand sq. ft. house
new_area = 1.7
predicted_price = w * new_area + b
print("Predicted house price:", predicted_price, "lakh")

plt.scatter(X, y, label = "Actual price")
plt.plot(X, w * X + b, 
         color = "red",
         label = "Regression line")
plt.xlabel("House area(1000 sq.ft.)")
plt.ylabel("House price (₹ lakh)")
plt.title("Simple Linear Regression")
plt.legend()
plt.show()