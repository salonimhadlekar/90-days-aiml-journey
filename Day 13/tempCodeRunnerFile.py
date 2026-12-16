X = np.array([0.5, 0.7, 0.9, 1.1, 1.3, 1.5, 1.6, 1.8, 2.0, 2.2])
# y = np.array([25, 35, 45, 55, 65, 75, 80, 90, 100, 110])

# w = 0
# b = 0
# learning_rate = 0.05
# epochs = 2000
# n = len(X)

# for i in range(epochs):
#     y_pred = w * X + b
#     mse = np.mean((y - y_pred) ** 2)

#     dw = (2/n) * np.sum((y_pred - y) * X)
#     db = (2/n) * np.sum(y_pred - y)

#     w = w - learning_rate * dw
#     b = b - learning_rate * db

#     if i % 2000 == 0:
#         print(f"Epoch {i}, MSE: {mse:.4f}")

# print("Final weight: ",w)
# print("Final bias: ",b)