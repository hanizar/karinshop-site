from django.db import models
from django_jalali.db import models as jmodels

# Create your models here.


class Post(models.Model):
    # image
    # author
    title = models.CharField(max_length=255)
    content = models.TextField()
    # tag
    # category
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