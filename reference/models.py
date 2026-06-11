# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.db import models


# Create your models here.
class PaperType(models.Model):
    type = models.CharField(max_length=500, verbose_name=u'Өгүүллийн төрөл')
    def __unicode__(self):
        return str(self.type)
    def __str__(self):
        return (self.type)

    class Meta:
        verbose_name = "Өгүүллийн төрөл"
        verbose_name_plural = "Өгүүллийн төрөл"

class Type(models.Model):
    type = models.CharField(max_length=500, verbose_name=u'Бүртгүүлэгчийн төлөв')
    def __unicode__(self):
        return str(self.type)
    def __str__(self):
        return (self.type)

    class Meta:
        verbose_name = "Бүртгүүлэгчийн төлөв"
        verbose_name_plural = "Бүртгүүлэгчийн төлөв"

class Title(models.Model):
    title = models.CharField(max_length=500, verbose_name=u'Цол хэргэм')
    def __unicode__(self):
        return str(self.title)
    def __str__(self):
        return (self.title)

    class Meta:
        verbose_name = "Цол хэргэм"
        verbose_name_plural = "Цол хэргэм"

class Topic(models.Model):
    name = models.CharField(null=True, blank=True, max_length=1000, verbose_name='Салбар хуралдааны нэр')

    def __unicode__(self):
        return str(self.name)
    def __str__(self):
        return (self.name)

    class Meta:
        verbose_name = "Салбар хуралдааны нэр"
        verbose_name_plural = "Салбар хуралдааны нэр"

class Country(models.Model):
    name = models.CharField(max_length=500, verbose_name=u'Улсын нэр /Монгол/')
    name_eng = models.CharField(max_length=500,null=True, blank=True, verbose_name=u'Улсын нэр /Англи/')
    def __unicode__(self):
        return str(self.name)
    def __str__(self):
        return (self.name)

    class Meta:
        verbose_name = "Улсын нэр"
        verbose_name_plural = "Улсын нэр"

class Menu(models.Model):
    menu_url = models.CharField(null=False, blank=False, max_length=1000, verbose_name='Цэсний зам')
    name = models.CharField(null=False, blank=False, max_length=500, verbose_name=u'Үндсэн цэс')
    is_show = models.BooleanField(default=True, verbose_name='Цэс харагдах эсэх')
    menu_order = models.IntegerField(null=True, blank=True, verbose_name='Харагдах дараалал')
    def __unicode__(self):
        return str(self.name)
    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Үндсэн цэс"
        verbose_name_plural = "Үндсэн цэс"

class SubMenu(models.Model):
    menu_url = models.CharField(null=True, blank=False, max_length=1000, verbose_name='Цэсний зам')
    menu = models.ForeignKey(Menu, null=True, blank=True, related_name="submenus", verbose_name='Үндсэн цэс', on_delete=models.CASCADE)
    name = models.CharField(null=True, blank=False,max_length=500, verbose_name=u'Дэд цэс')
    is_show = models.BooleanField(default=True, verbose_name='Цэс харагдах эсэх')
    menu_order = models.IntegerField(null=True, blank=True, verbose_name='Харагдах дараалал')
    def __unicode__(self):
        return str(self.name)
    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Дэд цэс"
        verbose_name_plural = "Дэд цэс"

class Slides(models.Model):
    slide_name = models.CharField(null=True, blank=False, max_length=1000, verbose_name='Слайдын нэр')
    slide = models.ImageField(null=False, blank=False, upload_to="slides", verbose_name='Слайдны зураг')
    is_show = models.BooleanField(default=True, verbose_name='Слайд харагдах эсэх')
    slide_order = models.IntegerField(null=True, blank=True, verbose_name='Харагдах дараалал')
    def __unicode__(self):
        return str(self.slide_name)
    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Слайд"
        verbose_name_plural = "Слайд"