from django.db import models
from django.contrib.auth.models import User

class Prediction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='predictions')
    ticker = models.CharField(max_length=20)
    start_date = models.DateField()
    end_date = models.DateField()
    rmse = models.FloatField(null=True, blank=True)
    mae = models.FloatField(null=True, blank=True)
    chart_image = models.ImageField(upload_to='predictions/', null=True, blank=True)
    future_predictions = models.JSONField(null=True, blank=True)  # Store next 7 days predictions
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.ticker} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"
