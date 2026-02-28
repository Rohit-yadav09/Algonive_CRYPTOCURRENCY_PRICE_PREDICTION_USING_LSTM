from django.contrib import admin
from .models import Prediction

@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):
    list_display = ['ticker', 'start_date', 'rmse', 'mae', 'created_at']
    list_filter = ['ticker', 'created_at']
    search_fields = ['ticker']
