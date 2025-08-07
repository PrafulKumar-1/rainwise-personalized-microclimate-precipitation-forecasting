import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from datetime import datetime, timedelta

# Generate synthetic historical weather data for a specific microclimate
def generate_synthetic_data(start_date, num_days):
    dates = [start_date + timedelta(days=i) for i in range(num_days)]
    temperatures = np.random.uniform(5, 30, num_days)  # Temperatures between 5 and 30 degrees Celsius
    humidity = np.random.uniform(50, 95, num_days)      # Humidity between 50% and 95%
    precipitation = np.random.choice([0, 0.1, 0.5, 1, 2], num_days, p=[0.6, 0.2, 0.1, 0.05, 0.05]) # Precipitation in mm
    data = {'date': dates, 'temperature': temperatures, 'humidity': humidity, 'precipitation': precipitation}
    return pd.DataFrame(data)

# Create a function to simulate real-time sensor readings
def simulate_sensor_reading():
    temperature = np.random.uniform(10, 25)  # Current temperature
    humidity = np.random.uniform(60, 90)    # Current humidity
    return temperature, humidity

# Main script
if __name__ == "__main__":
    # 1. Generate Historical Data
    start_date = datetime(2023, 1, 1)
    num_days = 365
    historical_data = generate_synthetic_data(start_date, num_days)

    # 2. Feature Engineering (Simple: Use temperature and humidity as features)
    X = historical_data[['temperature', 'humidity']]
    y = historical_data['precipitation']

    # 3. Split Data into Training and Testing Sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 4. Train a Linear Regression Model
    model = LinearRegression()
    model.fit(X_train, y_train)

    # 5. Evaluate the Model (on the test set)
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    print(f"Mean Squared Error on Test Set: {mse}")

    # 6. Simulate Real-time Sensor Reading
    current_temperature, current_humidity = simulate_sensor_reading()

    # 7. Make a Precipitation Prediction
    new_data = pd.DataFrame({'temperature': [current_temperature], 'humidity': [current_humidity]})
    predicted_precipitation = model.predict(new_data)[0]

    print(f"Current Temperature: {current_temperature:.2f}°C")
    print(f"Current Humidity: {current_humidity:.2f}%")
    print(f"Predicted Precipitation: {predicted_precipitation:.2f} mm")