from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from .forms import ComplaintForm
from .models import Complaint

class UserLoginView(LoginView):
    template_name = 'login.html'


@login_required
def dashboard(request):
    complaints = Complaint.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'dashboard.html', {'complaints': complaints})


from django.shortcuts import redirect
from .forms import ComplaintForm

@login_required
def create_complaint(request):
    if request.method == 'POST':
        form = ComplaintForm(request.POST)
        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.user = request.user
            complaint.save()
            return redirect('/dashboard/')
    else:
        form = ComplaintForm()

    return render(request, 'create_complaint.html', {'form': form})

