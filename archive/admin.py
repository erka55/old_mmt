from django.contrib import admin
from .models import Archive, ConfSection, Conf
from django.utils.html import format_html

# Register your models here.
class ArchiveAdmin(admin.ModelAdmin):
    search_fields = ('title', 'authors', 'published_year')
    list_display = ('conf', 'confSection', 'titlehtml', 'author')
    def author(self, obj):
        return format_html(obj.authors)
    def titlehtml(self, obj):
            return format_html(obj.title)
    author.allow_tags = True
    titlehtml.allow_tags = True
admin.site.register(Archive,ArchiveAdmin)

class ConfAdmin(admin.ModelAdmin):
    search_fields = ('id', 'name')
    list_display = ('id', 'name')
admin.site.register(Conf,ConfAdmin)

class ConfSectionAdmin(admin.ModelAdmin):
    search_fields = ('id', 'name')
    list_display = ('id', 'conf', 'name')
admin.site.register(ConfSection,ConfSectionAdmin)