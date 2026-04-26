from django.shortcuts import render

# Create your views here.


def blog_view(request):
    return render(request, 'blog/articles.html')

def blog_single_view(request):
    return render(request, 'blog/article-details.html')