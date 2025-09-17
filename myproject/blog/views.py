from django.shortcuts import render

# Create your views here.
from django.shortcuts import get_object_or_404
from .models import Blogpost, Category, Comment
from django.db.models import Count
from django.db.models import F

def blog_list(request):
    blogs= Blogpost.objects.all().order_by("-created_at")
    categories=Category.objects.annotate(post_count=Count("blogpost"))
    blog= Blogpost.objects.all().order_by("-created_at").first()
    business_news= Blogpost.objects.filter(category__title="Business")
    Topstory = Blogpost.objects.filter(category__title="Top-Story").first()
    mostview = Blogpost.objects.filter(category__title="mostview")
    
    
    return render(request, "base.html", {"blogs": blogs,"categories":categories, "blog":blog, "business_news": business_news, "TopStory": Topstory, "mostview": mostview,})



def blog_details(request, slug):
    blog = get_object_or_404(Blogpost, slug=slug)
    blogs = Blogpost.objects.all().order_by("-created_at")
    comment=Comment.objects.filter(post=blog)
    categories = Category.objects.all()
    comment_count = comment.count()
    Blogpost.objects.filter(pk=blog.pk).update(views=F('views') + 1)
    return render(request, "blog_details.html", {"blog":blog, "blogs": blogs, "comment": comment, "comment_count":comment_count, "categories": categories})

def regional_chamber_news(request):
    return render(request, "regional_chamber_news.html")

def national_chamber_news(request):
    return render(request, "national_chamber_news.html")

def international_chamber_news(request):
    return render(request, "international_chamber_news.html")
