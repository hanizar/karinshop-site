from django import template
from blog.models import Post
from blog.models import Category

register = template.Library()

@register.inclusion_tag('blog/latest-blog.html')
def latest_posts(arg=5):
    posts = Post.objects.filter(status=1)[:arg]
    return posts