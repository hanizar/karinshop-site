from django.contrib import admin
from blog.models import Post, Category
# Register your models here.

# @admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    date_hierarchy = 'created_date'
    # empty_value_display = '-empty-'
    # fields = ('title',)  #just can edit title when click on blog in admin panel
    # exclude = ('title',) #just this field didn't for edit
    list_display = ('title', 'author', 'count_views', 'status', 'published_date', 'created_date', 'updated_date')
    list_filter = ('status', 'author')
    # ordering = ['-created_date']
    search_fields = ['title', 'content']

admin.site.register(Category)
admin.site.register(Post, PostAdmin)