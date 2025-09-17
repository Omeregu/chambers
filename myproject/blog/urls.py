from django.urls import path
from .views import blog_list, blog_details, regional_chamber_news, national_chamber_news, international_chamber_news

app_name = "blog"

urlpatterns = [
    path("", blog_list, name="blog_list"),
    path("regional/", regional_chamber_news, name="regional_chamber_news"),
    path("national/", national_chamber_news, name="national_chamber_news"),
    path("international/", international_chamber_news, name="international_chamber_news"),
    path("<slug:slug>/", blog_details, name="blog_details"),
]