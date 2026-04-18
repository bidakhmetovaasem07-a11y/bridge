from django.shortcuts import render
from .models import Course
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views import generic

class SignUpView(generic.CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'

def index(request):
    courses = Course.objects.all()
    return render(request, 'bridge_app/index.html', {'courses': courses})
from django.contrib.auth.decorators import login_required

@login_required
def profile_view(request):
    # Мы просто берем текущего пользователя из запроса
    user = request.user
    return render(request, 'bridge_app/profile.html', {'user': user})