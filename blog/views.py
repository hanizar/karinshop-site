from django.shortcuts import render
from blog.models import Post

# Create your views here.


def blog_view(request):
    posts = Post.objects.filter(status=1)
    content = {'posts': posts}
    return render(request, 'blog/articles.html', content)

def blog_single_view(request):
    return render(request, 'blog/article-details.html')