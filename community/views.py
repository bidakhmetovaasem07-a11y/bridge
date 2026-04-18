from django.shortcuts import render, redirect
from .models import Post

def feed(request):
    if request.method == 'POST':
        text = request.POST.get('text')
        image = request.FILES.get('image')
        if text:
            # Создаем пост (пока привяжем к первому юзеру, если нет логина)
            Post.objects.create(author=request.user, text=text, image=image)
            return redirect('feed')

    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'community/feed.html', {'posts': posts})