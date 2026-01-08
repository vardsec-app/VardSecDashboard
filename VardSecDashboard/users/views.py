from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse

def user_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'users/login.html', {'error': 'Geçersiz kullanıcı adı veya şifre.'})
    else:
        return render(request, 'users/login.html')

@login_required
def dashboard(request):
    return render(request, 'users/dashboard.html')

@login_required
def start_test(request):
    # Burada basit bir phishing senaryosu sunabiliriz
    return HttpResponse("Bu bir phishing testidir. Bu senaryoda bir linke tıklamanız isteniyor... (Buraya daha sonra detaylı içerik ekleyebiliriz).")

@login_required
def micro_trainings(request):
    # Burada kullanıcıya sunulacak eğitimleri listeleyebiliriz
    return HttpResponse("Burada mikro eğitim videoları ve içerikleri göreceksiniz... (Buraya daha sonra detaylı içerik ekleyebiliriz).")