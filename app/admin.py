from django.contrib import admin
from django.test import tag
from .models import Profile 
from .models import Post , Profile, Tag


from .models import Post, Profile 
admin.site.register(Post)

# Register your models here.
admin.site.register(Profile)

admin.site.register(Tag)