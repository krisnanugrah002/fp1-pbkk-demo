from django.db import models
from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class Profile(models.Model):
    GENDER_CHOICES = [('M', 'Male'), ('F', 'Female')]
    ACTIVITY_CHOICES = [
        (1.2, 'Sedentary'),
        (1.375, 'Lightly Active'),
        (1.55, 'Moderately Active'),
        (1.725, 'Very Active'),
        (1.9, 'Extra Active'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    height = models.FloatField(help_text="Height in cm", default=170)
    weight = models.FloatField(help_text="Weight in kg", default=70)
    age = models.IntegerField(default=25)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, default='M')
    activity_level = models.FloatField(choices=ACTIVITY_CHOICES, default=1.2)
    
    bmi_result = models.FloatField(null=True, blank=True)
    tdee_result = models.FloatField(null=True, blank=True) # The calorie goal

    def __str__(self):
        return f"{self.user.username}'s Profile"

class DailyLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    food_name = models.CharField(max_length=200)
    food_weight = models.FloatField(help_text="Weight in grams")
    calories = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.food_name} - {self.calories} kcal"
