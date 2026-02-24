# 📈 Stock Price Prediction using Linear Regression 🤖  
![Python](https://img.shields.io/badge/Python-3.6+-blue?logo=python) ![pandas](https://img.shields.io/badge/pandas-Data%20Analysis-blue?logo=pandas) ![scikit-learn](https://img.shields.io/badge/scikit--learn-Linear%20Regression-orange?logo=scikit-learn) ![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-blue?logo=python) ![License](https://img.shields.io/badge/License-MIT-yellow) ![Status](https://img.shields.io/badge/Status-Active-brightgreen)

<p align="center">
  <img src="https://cdn-icons-png.flaticon.com/512/5479/5479278.png" alt="Stock Market Logo" width="140"/>
</p>

🚀 This project builds a **Linear Regression** model to predict stock prices using only historical date and closing price data. It demonstrates a complete regression pipeline with synthetic data: loading, preprocessing (converting dates to ordinal numbers), train‑test split, model training, evaluation (MSE, R²), and forecasting a future price. While the model is too simple for real‑world trading, it serves as an excellent educational example of regression with time‑series data.

---

## ✨ Key Features  
📊 **Synthetic Dataset** – Generates 100 days of random closing prices  
📅 **Date Preprocessing** – Converts dates to ordinal numbers for regression  
🧠 **Linear Regression** – Simple model to illustrate trend prediction  
📉 **Model Evaluation** – Mean Squared Error and R² score  
🔮 **Future Forecasting** – Predicts price on a user‑specified future date  
📈 **Visualization** – Plots actual prices and predicted points  

---

## 🧠 Tech Stack  
- **Language:** Python 🐍  
- **Libraries:** pandas, numpy, scikit‑learn, matplotlib  
- **Model:** Linear Regression  
- **Evaluation:** MSE, R² Score  

---

## 📦 Installation  

```bash
git clone https://github.com/SayabArshad/Stock-Price-Prediction-LinearRegression.git
cd Stock-Price-Prediction-LinearRegression
pip install pandas numpy scikit-learn matplotlib
```

---

## ▶️ Usage

Run the main script:

```bash
python "Stock Price Prediction.py"
```

The script will:

Generate a synthetic dataset of 100 days with random closing prices.

Convert dates to ordinal numbers.

Split data into training (80%) and testing (20%) sets.

Train a Linear Regression model.

Print MSE and R² on the test set.

Display a scatter plot of actual vs. predicted prices.

Predict the closing price on a specified future date (e.g., 2024‑12‑31).

---

## 📁 Project Structure

```
Stock-Price-Prediction-LinearRegression/
│-- Stock Price Prediction.py         
│-- README.md                          
│-- assets/                           
│    ├── code.JPG
│    ├── output.JPG
│    └── plot.JPG
```
---

## 🖼️ Interface Previews

| 📝 Code Snippet | 📊 Console Output |
|:---------------:|:-----------------:|
| ![Code Snippet](assets/code.JPG) | ![Output](assets/output.JPG) |

## 📈 Prediction Plot

![Prediction Plot](assets/plot.JPG)

---

## 💡 About the Project

Predicting stock prices is a notoriously difficult problem. This project takes a simplified approach by using only the date as a feature to predict the closing price. The data is synthetic (random prices), so the model performs poorly (R² near 0) and may even predict negative prices – this is expected and highlights the limitations of linear regression for non‑linear, noisy time‑series data. Despite its low accuracy, the project successfully illustrates the entire machine learning workflow: data preparation, model training, evaluation, and forecasting. It can serve as a foundation for more sophisticated models (e.g., adding moving averages, using ARIMA, or LSTM networks).

---

## 🧑‍💻 Author

**Developed by:** [Sayab Arshad Soduzai](https://github.com/SayabArshad) 👨‍💻

📅 **Version:** 1.0.0

📜 **License:** MIT License

---

## ⭐ Contributions

Contributions are welcome! Fork the repository, open issues, or submit pull requests to enhance functionality (e.g., using real stock data, adding technical indicators, trying other regression models).
If you find this project helpful, please ⭐ star the repository to show your support.

---

## 📧 Contact

For queries, collaborations, or feedback, reach out at **[sayabarshad789@gmail.com](mailto:sayabarshad789@gmail.com)**

---

📈 Predicting the unpredictable – a learning journey in regression.

---
