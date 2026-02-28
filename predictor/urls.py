from django.urls import path
from . import views

app_name = 'predictor'

urlpatterns = [
    # Authentication
    path('', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    
    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Prediction
    path('predict/', views.predict, name='predict'),
    path('history/', views.history, name='history'),
    path('results/<int:pk>/', views.prediction_detail, name='prediction_detail'),
    
    # Data Management
    path('upload-data/', views.upload_data, name='upload_data'),
    path('datasets/', views.datasets, name='datasets'),
    path('compare/', views.compare, name='compare'),
    path('export-csv/<int:pk>/', views.export_csv, name='export_csv'),
]
