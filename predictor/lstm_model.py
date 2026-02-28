import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_squared_error, mean_absolute_error
import torch
import torch.nn as nn
import io
import warnings
warnings.filterwarnings('ignore')

class LSTMModel(nn.Module):
    def __init__(self, input_size=1, hidden_size=50, num_layers=2, dropout=0.2):
        super(LSTMModel, self).__init__()
        self.hidden_size = hidden_size
        self.num_layers = num_layers
        self.lstm = nn.LSTM(input_size, hidden_size, num_layers, batch_first=True, dropout=dropout)
        self.fc1 = nn.Linear(hidden_size, 25)
        self.fc2 = nn.Linear(25, 1)
        
    def forward(self, x):
        device = x.device
        h0 = torch.zeros(self.num_layers, x.size(0), self.hidden_size).to(device)
        c0 = torch.zeros(self.num_layers, x.size(0), self.hidden_size).to(device)
        out, _ = self.lstm(x, (h0, c0))
        out = self.fc1(out[:, -1, :])
        out = self.fc2(out)
        return out

class CryptoPricePredictor:
    def __init__(self, ticker='BTC-USD', lookback=60):
        self.ticker = ticker
        self.lookback = lookback
        self.scaler = MinMaxScaler(feature_range=(0, 1))
        self.model = None
        self.data = None
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        
    def fetch_data(self, start_date='2020-01-01', end_date=None):
        self.data = yf.download(self.ticker, start=start_date, end=end_date, progress=False)
        return self.data
    
    def preprocess_data(self, train_split=0.8):
        prices = self.data['Close'].values.reshape(-1, 1)
        scaled_data = self.scaler.fit_transform(prices)
        
        X, y = [], []
        for i in range(self.lookback, len(scaled_data)):
            X.append(scaled_data[i-self.lookback:i, 0])
            y.append(scaled_data[i, 0])
        
        X, y = np.array(X), np.array(y)
        X = X.reshape(X.shape[0], X.shape[1], 1)
        
        split_idx = int(len(X) * train_split)
        self.X_train, self.X_test = X[:split_idx], X[split_idx:]
        self.y_train, self.y_test = y[:split_idx], y[split_idx:]
        
        return self.X_train, self.X_test, self.y_train, self.y_test
    
    def build_model(self, units=50, dropout=0.2):
        self.model = LSTMModel(input_size=1, hidden_size=units, num_layers=2, dropout=dropout)
        self.model = self.model.to(self.device)
        self.criterion = nn.MSELoss()
        self.optimizer = torch.optim.Adam(self.model.parameters(), lr=0.001)
        return self.model
    
    def train(self, epochs=50, batch_size=32, verbose=0):
        X_train_tensor = torch.FloatTensor(self.X_train).to(self.device)
        y_train_tensor = torch.FloatTensor(self.y_train).reshape(-1, 1).to(self.device)
        
        self.model.train()
        for epoch in range(epochs):
            for i in range(0, len(X_train_tensor), batch_size):
                batch_X = X_train_tensor[i:i+batch_size]
                batch_y = y_train_tensor[i:i+batch_size]
                
                outputs = self.model(batch_X)
                loss = self.criterion(outputs, batch_y)
                
                self.optimizer.zero_grad()
                loss.backward()
                self.optimizer.step()
            
            if verbose and (epoch + 1) % 10 == 0:
                print(f'Epoch [{epoch+1}/{epochs}], Loss: {loss.item():.4f}')
    
    def predict(self):
        self.model.eval()
        X_test_tensor = torch.FloatTensor(self.X_test).to(self.device)
        with torch.no_grad():
            predictions = self.model(X_test_tensor).cpu().numpy()
        
        predictions = self.scaler.inverse_transform(predictions)
        y_test_actual = self.scaler.inverse_transform(self.y_test.reshape(-1, 1))
        return predictions, y_test_actual
    
    def predict_future(self, days=7):
        """Predict future prices for specified number of days"""
        self.model.eval()
        
        # Get last sequence from data
        last_sequence = self.data['Close'].values[-self.lookback:]
        last_sequence_scaled = self.scaler.transform(last_sequence.reshape(-1, 1))
        
        future_predictions = []
        current_sequence = last_sequence_scaled.copy()
        
        for _ in range(days):
            # Prepare input
            X_input = torch.FloatTensor(current_sequence.reshape(1, self.lookback, 1)).to(self.device)
            
            # Predict next value
            with torch.no_grad():
                next_pred = self.model(X_input).cpu().numpy()
            
            future_predictions.append(next_pred[0, 0])
            
            # Update sequence
            current_sequence = np.append(current_sequence[1:], next_pred[0])
        
        # Inverse transform predictions
        future_predictions = self.scaler.inverse_transform(np.array(future_predictions).reshape(-1, 1))
        
        return future_predictions
    
    def evaluate(self, predictions, actual):
        rmse = np.sqrt(mean_squared_error(actual, predictions))
        mae = mean_absolute_error(actual, predictions)
        return rmse, mae
    
    def generate_chart(self, predictions, actual):
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
        
        ax1.plot(actual, label='Actual Price', color='blue')
        ax1.plot(predictions, label='Predicted Price', color='red', alpha=0.7)
        ax1.set_title(f'{self.ticker} Price Prediction')
        ax1.set_xlabel('Time')
        ax1.set_ylabel('Price (USD)')
        ax1.legend()
        ax1.grid(True)
        
        ax2.plot(self.data.index, self.data['Close'], label='Historical Price')
        ax2.set_title(f'{self.ticker} Historical Prices')
        ax2.set_xlabel('Date')
        ax2.set_ylabel('Price (USD)')
        ax2.legend()
        ax2.grid(True)
        
        plt.tight_layout()
        
        buffer = io.BytesIO()
        plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight')
        buffer.seek(0)
        plt.close()
        
        return buffer
