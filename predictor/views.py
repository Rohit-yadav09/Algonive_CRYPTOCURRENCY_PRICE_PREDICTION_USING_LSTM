from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.core.files.base import ContentFile
from .models import Prediction
from .lstm_model import CryptoPricePredictor
import matplotlib
matplotlib.use('Agg')
from datetime import datetime, timedelta
import pandas as pd

# ==================== Authentication Views ====================

def login_view(request):
    """User login page"""
    if request.user.is_authenticated:
        return redirect('predictor:dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('predictor:dashboard')
        else:
            messages.error(request, 'Invalid username or password')
    
    return render(request, 'predictor/login.html')

def register_view(request):
    """User registration page"""
    if request.user.is_authenticated:
        return redirect('predictor:dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')  # Changed from 'password'
        password2 = request.POST.get('password2')
        
        if password1 != password2:
            messages.error(request, '⚠️ Passwords do not match')
            return render(request, 'predictor/register.html')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, '⚠️ Username already exists')
            return render(request, 'predictor/register.html')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, '⚠️ Email already registered')
            return render(request, 'predictor/register.html')
        
        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()
        
        messages.success(request, '✅ Account created successfully! Please login.')
        return redirect('predictor:login')
    
    return render(request, 'predictor/register.html')

def logout_view(request):
    """User logout"""
    logout(request)
    messages.success(request, 'Logged out successfully')
    return redirect('predictor:login')

# ==================== Dashboard Views ====================

@login_required
def dashboard(request):
    """Main dashboard with statistics"""
    total_predictions = Prediction.objects.filter(user=request.user).count()
    recent_predictions = Prediction.objects.filter(user=request.user).order_by('-created_at')[:5]
    
    # Calculate average metrics
    predictions = Prediction.objects.filter(user=request.user)
    avg_rmse = sum(p.rmse for p in predictions if p.rmse) / max(len(predictions), 1)
    avg_mae = sum(p.mae for p in predictions if p.mae) / max(len(predictions), 1)
    
    context = {
        'total_predictions': total_predictions,
        'recent_predictions': recent_predictions,
        'avg_rmse': avg_rmse,
        'avg_mae': avg_mae,
    }
    return render(request, 'predictor/dashboard.html', context)

# ==================== Prediction Views ====================

@login_required
def predict(request):
    """Create new prediction"""
    if request.method == 'POST':
        data_source = request.POST.get('data_source', 'yahoo')
        lookback = int(request.POST.get('lookback', 60))
        epochs = int(request.POST.get('epochs', 20))
        batch_size = int(request.POST.get('batch_size', 64))
        
        try:
            # Initialize predictor
            if data_source == 'csv':
                csv_file = request.FILES.get('csv_file')
                if not csv_file:
                    messages.error(request, 'Please upload a CSV file')
                    return redirect('predictor:dashboard')
                
                # Read CSV file
                df = pd.read_csv(csv_file)
                
                # Check for required columns
                if 'Date' not in df.columns:
                    messages.error(request, 'CSV must have a "Date" column')
                    return redirect('predictor:dashboard')
                
                # Find price column
                price_col = None
                for col in ['Close', 'close', 'Price', 'price']:
                    if col in df.columns:
                        price_col = col
                        break
                
                if not price_col:
                    messages.error(request, 'CSV must have a "Close" or "Price" column')
                    return redirect('predictor:dashboard')
                
                # Prepare data
                df['Date'] = pd.to_datetime(df['Date'])
                df = df.set_index('Date')
                df = df[[price_col]].rename(columns={price_col: 'Close'})
                
                ticker = f"CSV_{csv_file.name}"
                start_date = df.index.min().strftime('%Y-%m-%d')
                
                predictor = CryptoPricePredictor(ticker=ticker, lookback=lookback)
                predictor.data = df
                
            else:
                ticker = request.POST.get('coin_name', 'BTC-USD')  # Changed from 'ticker' to 'coin_name'
                start_date = request.POST.get('start_date', '2020-01-01')
                
                predictor = CryptoPricePredictor(ticker=ticker, lookback=lookback)
                predictor.fetch_data(start_date=start_date)
            
            # Preprocess and train
            predictor.preprocess_data(train_split=0.8)
            predictor.build_model(units=50, dropout=0.2)
            predictor.train(epochs=epochs, batch_size=batch_size, verbose=0)
            
            # Predict and evaluate
            predictions, actual = predictor.predict()
            rmse, mae = predictor.evaluate(predictions, actual)
            
            # Predict future 7 days
            future_preds = predictor.predict_future(days=7)
            future_data = {
                'predictions': future_preds.flatten().tolist(),
                'dates': [(datetime.now() + timedelta(days=i+1)).strftime('%Y-%m-%d') for i in range(7)]
            }
            
            # Generate chart
            chart_buffer = predictor.generate_chart(predictions, actual)
            
            # Save prediction
            prediction = Prediction(
                user=request.user,
                ticker=ticker,
                start_date=start_date,
                end_date=datetime.now().date(),
                rmse=rmse,
                mae=mae,
                future_predictions=future_data
            )
            prediction.chart_image.save(
                f'{ticker}_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png',
                ContentFile(chart_buffer.getvalue()),
                save=True
            )
            
            messages.success(request, f'Prediction completed! RMSE: ${rmse:.2f}, MAE: ${mae:.2f}')
            return redirect('predictor:prediction_detail', pk=prediction.pk)
            
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
            return redirect('predictor:dashboard')
    
    return redirect('predictor:dashboard')

@login_required
def history(request):
    """View all predictions"""
    predictions = Prediction.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'predictor/history.html', {'predictions': predictions})

@login_required
def prediction_detail(request, pk):
    """View single prediction detail"""
    prediction = get_object_or_404(Prediction, pk=pk, user=request.user)
    return render(request, 'predictor/prediction_detail.html', {'prediction': prediction})

# ==================== Data Management Views ====================

@login_required
def upload_data(request):
    """Upload CSV data page"""
    return render(request, 'predictor/upload_data.html')

@login_required
def datasets(request):
    """View available datasets"""
    return render(request, 'predictor/datasets.html')

@login_required
def compare(request):
    """Compare predictions"""
    predictions = Prediction.objects.filter(user=request.user).order_by('-created_at')[:10]
    return render(request, 'predictor/compare.html', {'predictions': predictions})

@login_required
def export_csv(request, pk):
    """Export prediction data to CSV"""
    import csv
    from django.http import HttpResponse
    
    prediction = get_object_or_404(Prediction, pk=pk, user=request.user)
    
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="prediction_{prediction.ticker}_{prediction.created_at.strftime("%Y%m%d")}.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['Cryptocurrency', 'Start Date', 'End Date', 'RMSE', 'MAE', 'Created At'])
    writer.writerow([
        prediction.ticker,
        prediction.start_date,
        prediction.end_date,
        f'${prediction.rmse:.2f}',
        f'${prediction.mae:.2f}',
        prediction.created_at.strftime('%Y-%m-%d %H:%M:%S')
    ])
    
    return response
