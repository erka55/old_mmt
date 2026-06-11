# -*-coding: utf-8 -*-
from django import template
from reference.models import SubMenu
from archive.models import Archive

register = template.Library()

@register.filter(name='category')
def category(menu):
    items = SubMenu.objects.filter(menu=menu, is_show=True).order_by('menu_order')
    return items

@register.filter(name='archive')
def archive(section):
    items = Archive.objects.filter(confSection=section)
    return items