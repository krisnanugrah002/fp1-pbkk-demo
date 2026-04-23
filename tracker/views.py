from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.db.models import Sum
from .forms import RegistrationForm, DailyLogForm
from .models import Profile, DailyLog

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            
            # Logic Calculation (Mifflin-St Jeor)
            h = form.cleaned_data['height']
            w = form.cleaned_data['weight']
            a = form.cleaned_data['age']
            g = form.cleaned_data['gender']
            act = float(form.cleaned_data['activity_level'])
            
            # BMI
            bmi = w / ((h/100)**2)
            
            # BMR
            if g == 'M':
                bmr = (10 * w) + (6.25 * h) - (5 * a) + 5
            else:
                bmr = (10 * w) + (6.25 * h) - (5 * a) - 161
            
            tdee = bmr * act
            
            Profile.objects.create(
                user=user,
                height=h,
                weight=w,
                age=a,
                gender=g,
                activity_level=act,
                bmi_result=round(bmi, 2),
                tdee_result=round(tdee, 0)
            )
            login(request, user)
            return redirect('dashboard')
    else:
        form = RegistrationForm()
    return render(request, 'register.html', {'form': form})

@login_required
def dashboard(request):
    today = timezone.now().date()
    profile = request.user.profile
    logs = DailyLog.objects.filter(user=request.user, created_at__date=today)
    
    total_consumed = logs.aggregate(Sum('calories'))['calories__sum'] or 0
    remaining = profile.tdee_result - total_consumed
    
    if request.method == 'POST':
        form = DailyLogForm(request.POST)
        if form.is_valid():
            log = form.save(commit=False)
            log.user = request.user
            log.save()
            return redirect('dashboard')
    else:
        form = DailyLogForm()
        
    context = {
        'profile': profile,
        'logs': logs,
        'total_consumed': total_consumed,
        'remaining': remaining,
        'form': form
    }
    return render(request, 'dashboard.html', context)

@login_required
def history(request):
    logs = DailyLog.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'history.html', {'logs': logs})

@login_required
def delete_log(request, pk):
    log = get_object_or_404(DailyLog, pk=pk, user=request.user)
    log.delete()
    return redirect('history')