from django.shortcuts import render, get_object_or_404
from blog.models import Post

# Create your views here.


def blog_view(request):
    posts = Post.objects.filter(status=1)
    content = {'posts': posts}
    return render(request, 'blog/articles.html', content)

def blog_single_view(request, pid):
    # posts = Post.objects.filter(status=1)
    # post = get_object_or_404(Post, id=pid)
    """above 2 line or just use line post variable"""
    # posts = Post.objects.get(pk=pid)

    post = get_object_or_404(Post, id=pid, status=1)
    content = {'post': post}
    return render(request, 'blog/article-details.html', content)