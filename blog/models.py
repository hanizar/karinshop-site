from django.db import models
from django_jalali.db import models as jmodels
from django.contrib.auth.models import User

""" utilize jmodels.jDateTimeField for show persian time
in blog's card and admin panel

for this you should to using from django_jalali.db
import models as jmodels in model blog file and write
'django_jalali' in installapp in setting file """

#  Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Post(models.Model):
    image = models.ImageField(upload_to= 'blog/', default='blog/default.webp')
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    title = models.CharField(max_length=255)
    content = models.TextField()
    # tag
    category = models.ManyToManyField(Category)
    count_views = models.IntegerField(default=0)
    status = models.BooleanField(default=False)
    published_date = jmodels.jDateTimeField(null=True, blank=True)
    created_date = jmodels.jDateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)

    # when u wanna general option use for all model
    class Meta:
        ordering = ['-created_date']
        verbose_name = 'one post'
        verbose_name_plural = 'posts' 

    def __str__(self):
        return self.title
        # return "{} - {}".format(self.title, self.id)

    def snippets(self):
        return self.content[:100] + '...'
