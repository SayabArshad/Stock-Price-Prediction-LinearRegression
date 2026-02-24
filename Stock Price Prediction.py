#import libraries
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
import matplotlib.pyplot as plt

# sample historical stock price data
data = {
    'Date': pd.date_range(start='1/1/2020', periods=100),
    'Close': np.random.rand(100) * 100
}
# create a DataFrame
df = pd.DataFrame(data)

# Prepare the data
df['Date'] = df['Date'].map(pd.Timestamp.toordinal)

print(df.head())
X = df[['Date']].values
y = df['Close'].values

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create and train the model
model = LinearRegression()
model.fit(X_train, y_train)
print("Model trained.")

# Make predictions
y_pred = model.predict(X_test)

# Evaluate the model
mse = mean_squared_error(y_test, y_pred)
r2 = model.score(X_test, y_test)
print(f'Mean Squared Error: {mse:.4f}')
print(f'R^2 Score: {r2:.4f}')

# Plot the results
plt.figure(figsize=(10, 6))
plt.plot(df['Date'], df['Close'], label='Actual Prices')
plt.plot(X_test, y_pred, 'ro', label='Predicted Prices')
plt.xlabel('Date')
plt.ylabel('Stock Price')
plt.title('Stock Price Prediction')
plt.legend()
plt.show()


future_date = pd.Timestamp('2024-12-31').toordinal()

future_date = pd.DataFrame({'Date': [future_date]})
predicted_price = model.predict(future_date)
print(f'Predicted stock price on 2024-12-31: ${predicted_price[0]:.2f}')
