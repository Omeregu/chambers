from django.db import models
from django.contrib.auth.models import User
from djangocms_text_ckeditor.fields import HTMLField
from django.utils.text import slugify
# from cloudinary.models import CloudinaryField
import math
import re
from django.utils.html import strip_tags 

class Category(models.Model):
    title = models.CharField(max_length=255)

    description= models.CharField(max_length=255, null=True)
    created_at=models.DateField(auto_now_add=True, null=True)
    image=models.ImageField(upload_to="blog_images", default="img.jpg")


    def __str__(self):
        return self.title
    
    



# Create your models here.
class Blogpost(models.Model):
    title = models.CharField(max_length=255)
    category = models.ForeignKey(Category,on_delete=models.CASCADE, null=True)
    slug = models.SlugField(unique=True, blank=True, null=True)
    views=models.PositiveBigIntegerField(default=0)
    shares=models.PositiveBigIntegerField(default=0)
    Content = HTMLField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='blog_images/', null=True, blank=True)
    # image = cloudinaryField('image', default="image.jpg")
    created_at = models.DateTimeField(auto_now_add=True)
    published_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    
    def reading_time(self):
        clean_text = strip_tags(self.Content)
        word_count =len(re.findall(r'\w+', clean_text))
        minutes= math.ceil(word_count /200)
        return minutes
    

class Comment(models.Model):
    post = models.ForeignKey(Blogpost, on_delete=models.CASCADE)
    comment_title=models.CharField(max_length=255)
    author=models.ForeignKey(User, on_delete=models.CASCADE)
    created_at=models.DateField(auto_now_add=True)


    def __str__(self):
        return self.comment_title