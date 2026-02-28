# 🤖 Crypto LSTM - AI-Powered Cryptocurrency Price Prediction

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-4.2+-green.svg)](https://www.djangoproject.com/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-red.svg)](https://pytorch.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A full-stack web application for predicting cryptocurrency prices using LSTM (Long Short-Term Memory) neural networks. Built with Django, PyTorch, and modern web technologies.

![Crypto LSTM Dashboard](https://via.placeholder.com/800x400/0a0e27/00d4ff?text=Crypto+LSTM+Dashboard)

## ✨ Features

### 🎯 Core Functionality
- **50+ Cryptocurrencies** - Bitcoin, Ethereum, and 48+ other coins
- **LSTM Neural Network** - Multi-layer architecture with dropout regularization
- **Real-time Predictions** - Fetch live data from Yahoo Finance API
- **Next 7 Days Forecast** - AI-powered future price predictions
- **GPU Support** - Automatic CUDA detection for faster training

### 📊 Analytics & Visualization
- **Performance Metrics** - RMSE, MAE calculations
- **Interactive Charts** - Historical vs predicted price visualization
- **Comparison Tool** - Compare multiple predictions side-by-side
- **Export Options** - Download charts (PNG) and data (CSV)

### 🎨 User Experience
- **Professional Dark Theme** - Modern AI-themed interface
- **User Authentication** - Secure login/registration system
- **Prediction History** - Track all your predictions
- **Share Functionality** - Share predictions via link

## 🚀 Quick Start

### Prerequisites
```bash
Python 3.9+
pip (Python package manager)
```

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/crypto-lstm.git
cd crypto-lstm
```

2. **Create virtual environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run migrations**
```bash
python manage.py migrate
```

5. **Create superuser (optional)**
```bash
python manage.py createsuperuser
```

6. **Start development server**
```bash
python manage.py runserver
```

7. **Access the application**
```
http://localhost:8000/
```

## 🔄 Git Workflow

### Initial Setup
```bash
# Initialize Git repository
git init

# Add all files
git add .

# First commit
git commit -m "🚀 Initial commit: Crypto LSTM AI Price Prediction"

# Add remote repository (replace with your GitHub repo URL)
git remote add origin https://github.com/Rohit-yadav09/crypto-lstm.git

# Push to GitHub
git push -u origin main
```

### Regular Updates
```bash
# Check status
git status

# Add changes
git add .

# Commit with message
git commit -m "✨ Add new feature"

# Push to GitHub
git push origin main
```

### Branch Management
```bash
# Create new feature branch
git checkout -b feature/new-feature

# Switch between branches
git checkout main
git checkout feature/new-feature

# Merge feature to main
git checkout main
git merge feature/new-feature

# Delete branch after merge
git branch -d feature/new-feature
```

### Useful Git Commands
```bash
# View commit history
git log --oneline

# Undo last commit (keep changes)
git reset --soft HEAD~1

# Discard local changes
git checkout -- .

# Pull latest changes
git pull origin main

# Clone specific branch
git clone -b branch-name https://github.com/Rohit-yadav09/crypto-lstm.git
```

## 📦 Dependencies

### Core Frameworks
- **Django 4.2+** - Web framework
- **PyTorch 2.0+** - Deep learning framework

### Data & ML
- **yfinance** - Cryptocurrency data fetching
- **pandas** - Data manipulation
- **numpy** - Numerical computing
- **scikit-learn** - Data preprocessing

### Visualization
- **matplotlib** - Chart generation
- **Pillow** - Image processing

## 🏗️ Project Structure

```
crypto-lstm/
├── predictor/              # Main Django app
│   ├── models.py          # Database models
│   ├── views.py           # View controllers
│   ├── urls.py            # URL routing
│   ├── lstm_model.py      # LSTM implementation
│   ├── templates/         # HTML templates
│   │   └── predictor/
│   │       ├── login.html
│   │       ├── register.html
│   │       ├── dashboard.html
│   │       ├── history.html
│   │       ├── prediction_detail.html
│   │       ├── compare.html
│   │       ├── datasets.html
│   │       └── upload_data.html
│   └── templatetags/      # Custom template filters
├── static/                # Static files
│   ├── css/
│   │   └── style.css     # Main stylesheet
│   └── js/
│       └── datasets.js   # Dataset interactions
├── media/                 # User uploads
│   └── predictions/      # Generated charts
├── crypto_project/        # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── manage.py
├── requirements.txt
└── README.md
```

## 🎮 Usage

### 1. Create a Prediction

1. Login to your account
2. Navigate to Dashboard
3. Select a cryptocurrency (e.g., BTC-USD)
4. Choose date range
5. Set training parameters:
   - Epochs: 20-30 (recommended)
   - Batch Size: 64 (balanced)
6. Click "Train AI Model & Predict"
7. Wait 30-60 seconds for training
8. View results with next 7 days forecast

### 2. View History

- Access all your past predictions
- Click on any prediction to view details
- Export data as CSV
- Download charts as PNG
- Share predictions via link

### 3. Compare Predictions

- Compare up to 10 predictions side-by-side
- View RMSE and MAE metrics
- Analyze performance across different cryptocurrencies

### 4. Explore Datasets

- Browse 50+ available cryptocurrencies
- View detailed information for each coin
- Click "Use This Dataset" to auto-fill dashboard

## 🧠 LSTM Model Architecture

```python
Model: Multi-layer LSTM
├── Input Layer: Time series sequences (60 days lookback)
├── LSTM Layer 1: 50 units + Dropout (0.2)
├── LSTM Layer 2: 50 units + Dropout (0.2)
├── Dense Layer 1: 25 units
└── Output Layer: 1 unit (price prediction)

Optimizer: Adam
Loss Function: MSE (Mean Squared Error)
Training: 20 epochs, batch size 64
```

## 📊 Performance Metrics

### Evaluation Metrics
- **RMSE** (Root Mean Square Error) - Measures prediction accuracy
- **MAE** (Mean Absolute Error) - Average absolute difference

### Typical Results
- Bitcoin (BTC): RMSE ~$3,000-$8,000
- Ethereum (ETH): RMSE ~$200-$500
- Training Time: 30-60 seconds (CPU), 15-30 seconds (GPU)

## 🔧 Configuration

### Database
Default: SQLite (development)

For production, update `settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'crypto_lstm_db',
        'USER': 'your_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Security
Before deployment:
```python
# settings.py
DEBUG = False
SECRET_KEY = 'your-secret-key-here'
ALLOWED_HOSTS = ['yourdomain.com']
```



## 🙏 Acknowledgments

- **Yahoo Finance API** - Real-time cryptocurrency data
- **PyTorch** - Deep learning framework
- **Django** - Web framework
- **Chart.js** - Data visualization


---

**Made with ❤️ and AI**

⭐ Star this repo if you find it helpful!
