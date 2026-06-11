# -*- coding: utf-8 -*-
from django.contrib import admin
from web.models import Attendance, Info, PageInfo, Subscribe, UploadPaper

# Register your models here.
class UploadPaperAdmin(admin.ModelAdmin):
    search_fields = ['title']
    list_display = ['topic', 'type', 'title','file_link']
    def file_link(self, obj):
        if obj.pdf:
            return "<a href='%s' download>ТАТАХ</a>" % (obj.pdf.url)
        else:
            return "Файл хавсаргаагүй"
    file_link.allow_tags = True
    file_link.short_description = 'Файл татах'	
admin.site.register(UploadPaper, UploadPaperAdmin)

class AttendanceAdmin(admin.ModelAdmin):
    search_fields = ['address']
    list_display = ['role', 'title', 'organization', 'department']
admin.site.register(Attendance, AttendanceAdmin)

class InfoAdmin(admin.ModelAdmin):
    search_fields = ('tab_title', 'more', 'name', 'date')
    list_display = ['tab_title', 'name', 'format_date', 'image_tag']
    def image_tag(self, obj):
        return '<img src="/static/upload/%s" style="max-width:320; max-height: 89px;" />' % (obj.logo.url)
    image_tag.allow_tags = True
    image_tag.short_description = 'Лого'

    def format_date(self, obj):
        return obj.date.strftime('%Y-%m-%d %H:%M %P')

    format_date.admin_order_field = 'date'
    format_date.short_description = 'Хурал болох огноо'

admin.site.register(Info,InfoAdmin)

class PageInfoAdmin(admin.ModelAdmin):
    search_fields = ['id', 'more', 'more_eng']
    list_display = ['id', 'menu', 'submenu']
admin.site.register(PageInfo,PageInfoAdmin)

class SubscribeAdmin(admin.ModelAdmin):
    #search_fields = ['email', 'is_send']
    list_display = ['email', 'is_send']
    #list_editable = ['email', 'is_send']
admin.site.register(Subscribe,SubscribeAdmin)


