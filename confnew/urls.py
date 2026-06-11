"""confnew URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/1.9/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  url(r'^$', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  url(r'^$', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import re_path as url, include
    2. Add a URL to urlpatterns:  url(r'^blog/', include('blog.urls'))
"""
from django.urls import re_path as url, include
from django.contrib import admin
from confnew import views

urlpatterns = [
    url(r'^admin/', admin.site.urls),
    url(r'^tinymce/', include('tinymce.urls')),
    url(r'^chaining/', include('smart_selects.urls')),
    url(r'^ckeditor/', include('ckeditor_uploader.urls')),
    url(r'^$', views.home, name='home'),
    url(r'^general/contact/', views.contact, name='contact'),
    url(r'^email/', views.email, name='email'),
    url(r'^login/', views.login, name='login'),
    url(r'^logout/', views.logout, name='logout'),
    url(r'^paper/delete/(?P<id>\d+)/$', views.delete, name='delete'),
    url(r'^sendemail/', views.sendemail, name='sendemail'),
    url(r'^archive/(?P<year>\w+)/$', views.archive, name='archive'),
    url(r'^callpaper/submissionpaper/', views.paper, name='paper'),
    url(r'^editpaper/(?P<id>\w+)/$', views.edit_paper, name='edit_paper'),
    url(r'^(?P<menu>\w+)/(?P<sub_menu>\w+)/$', views.info, name='info'),
]
