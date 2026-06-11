# -*- coding: utf-8 -*-
from django.contrib import admin
from reference.models import Country, Title, Menu, SubMenu, Type, Topic, PaperType, Slides
# Register your models here.

class PaperTypeAdmin(admin.ModelAdmin):
    search_fields = ('id', 'type')
    list_display = ('id', 'type')
admin.site.register(PaperType,PaperTypeAdmin)

class TypeAdmin(admin.ModelAdmin):
    search_fields = ('id', 'type')
    list_display = ('id', 'type')
admin.site.register(Type,TypeAdmin)

class TitleAdmin(admin.ModelAdmin):
    search_fields = ('id', 'title')
    list_display = ('id', 'title')
admin.site.register(Title,TitleAdmin)

class TopicAdmin(admin.ModelAdmin):
    search_fields = ('id', 'name')
    list_display = ('id', 'name')
admin.site.register(Topic, TopicAdmin)

class CountryAdmin(admin.ModelAdmin):
    search_fields = ('id', 'name', 'name_eng')
    list_display = ('id', 'name', 'name_eng')

admin.site.register(Country,CountryAdmin)

class MenuAdmin(admin.ModelAdmin):
    search_fields = ('id', 'name', 'menu_url')
    list_display = ('id', 'name', 'menu_url')

admin.site.register(Menu,MenuAdmin)

class SubMenuAdmin(admin.ModelAdmin):
    search_fields = ('menu','name', 'menu_url')
    list_display = ('menu','name', 'menu_url', 'menu_order')

admin.site.register(SubMenu,SubMenuAdmin)

class SlidesAdmin(admin.ModelAdmin):
    search_fields = ('slide_name',)
    list_display = ('slide_name', 'is_show', 'slide_order', 'slide_tag', 'file_link')
    def slide_tag(self, obj):
        return '<img src="/static/upload/%s" style="max-width:320; max-height: 89px;" />' % (obj.slide.url)
    slide_tag.allow_tags = True
    slide_tag.short_description = 'Слайд зураг'

    def file_link(self, obj):
        if obj.slide:
            return "<a href='/static/upload/%s' download>ТАТАХ</a>" % (obj.slide.url)
        else:
            return "Слайд зураг хавсаргаагүй"
    file_link.allow_tags = True
    file_link.short_description = 'Слайд зураг татах'

admin.site.register(Slides,SlidesAdmin)