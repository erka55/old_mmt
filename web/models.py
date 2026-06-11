# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import os
import datetime
from django.db import models
from django.conf import settings
from tinymce.models import HTMLField
from ckeditor.fields import RichTextField
from django.contrib.auth.models import User
from smart_selects.db_fields import ChainedForeignKey, ChainedManyToManyField, GroupedForeignKey
from reference.models import Title, Country, SubMenu, Menu, Type, Topic, PaperType

# Create your models here.
def replace_name_oldpaper(instance, filename):
    today = datetime.datetime.now()
    dir_name = 'oldpaper/' + str(today.year) + '/'
    return upload_name(dir_name, filename)

def replace_name_callpaper(instance, filename):
    today = datetime.datetime.now()
    dir_name = 'callpaper/' + str(today.year) + '/'
    return upload_name(dir_name, filename)

def replace_name_cochair1(instance, filename):
    today = datetime.datetime.now()
    dir_name = 'cochair1/' + str(today.year) + '/'
    return upload_name(dir_name, filename)

def replace_name_cochair(instance, filename):
    today = datetime.datetime.now()
    dir_name = 'cochair/' + str(today.year) + '/'
    return upload_name(dir_name, filename)

def replace_name_banner(instance, filename):
    today = datetime.datetime.now()
    dir_name = 'baner/' + str(today.year) + '/'
    return upload_name(dir_name, filename)

def replace_name_paper(instance, filename):
    today = datetime.datetime.now()
    dir_name = '/static/upload/paper_pdf/'
    return upload_name(dir_name, filename)

def replace_name_callpaper(instance, filename):
    today = datetime.datetime.now()
    dir_name = '/static/upload/callpaper/' + str(today.year) + '/'
    return upload_name(dir_name, filename)

def upload_name(dir_name, filename):
    file_root, file_ext = os.path.splitext(filename)
    file_root = str(datetime.datetime.now())
    name = os.path.join(dir_name, file_root + file_ext.lower())
    return name

class Subscribe(models.Model):
    email = models.EmailField(null=True, blank=True, max_length=1000, verbose_name='И-Мэйл')
    is_send = models.BooleanField(default=False, verbose_name=u'Илгээх эсэх')

    def __unicode__(self):
        return str(self.email)
    def __str__(self):
        return (self.email)

    class Meta:
        verbose_name = "Хурлын тухай мэдээлэл хүлээж авах е-мэйл хаяг"
        verbose_name_plural = "Хурлын тухай мэдээлэл хүлээж авах е-мэйл хаяг"

class UploadPaper(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    topic = models.ForeignKey(Topic, null=True, blank=True, verbose_name='Хурлын сэдэв', on_delete=models.CASCADE)
    type = models.ForeignKey(PaperType, null=False, blank=False, verbose_name='ЭШӨ -ийн төрөл', on_delete=models.CASCADE)
    title = models.CharField(null=False, blank=False, max_length=1000, verbose_name='ЭШӨ -ийн сэдэв')
    pdf = models.FileField(null=False, blank=False, upload_to=replace_name_paper, verbose_name='ЭШӨ файл')
    upload_date = models.DateTimeField(default=datetime.datetime.now());

    def __unicode__(self):
        return '%s %s' % (self.topic, self.type)

    def __str__(self):
        return '%s %s' % (self.topic, self.type)

    class Meta:
        ordering = ['-id']
        verbose_name = "Онлайнаар илгээсэн өгүүлэл"
        verbose_name_plural = "Онлайнаар илгээсэн өгүүлэлүүд"

class Attendance(models.Model):
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.CASCADE)
    role = models.ForeignKey(Type, null=False, blank=False, verbose_name='Үүрэг', on_delete=models.CASCADE)
    topic = models.ForeignKey(Topic, null=True, blank=True, verbose_name='Хурлын сэдэв', on_delete=models.CASCADE)
    title = models.ForeignKey(Title, null=False, blank=False, verbose_name='Цол хэргэм', on_delete=models.CASCADE)
    # lastName = models.CharField(null=False, blank=False, max_length=1000, verbose_name='Овог')
    # firstname = models.CharField(null=False, blank=False, max_length=1000, verbose_name='Нэр')
    # email = models.EmailField(null=False, blank=False, max_length=100, verbose_name='И-Мэйл')
    phone = models.CharField(null=True, blank=True, max_length=100, verbose_name='Утас')
    organization = models.CharField(null=True, blank=True, max_length=1000, verbose_name='Байгууллага')
    department = models.CharField(null=True, blank=True, max_length=1000, verbose_name='Салбар/Тэнхим')
    address = models.TextField(null=True, blank=True, max_length=1000, verbose_name='Хаяг/Байршил')

    def __unicode__(self):
        return '%s %s' % (self.user.last_name, self.user.first_name)
    def __str__(self):
        return '%s %s' % (self.user.last_name, self.user.first_name)

    class Meta:
        verbose_name = "Хуралд оролцогчдийн бүртгэл"
        verbose_name_plural = "Хуралд оролцогчдийн бүртгэл"

class Info(models.Model):
    tab_title = models.CharField(null=True, blank=True, max_length=500, verbose_name='Вебийн гарчиг')
    logo = models.ImageField(null=True, blank=False, upload_to='logo', verbose_name='Лого', help_text='230x90 фиксель зураг зохимжтой')
    name = models.TextField(null=False, blank=False, max_length=1000, verbose_name='Хурлын нэр')
    date = models.DateTimeField(null=False, blank=False, verbose_name='Хурлын хугацаа')
    more = RichTextField(null=True, blank=True, verbose_name=u'Хурлын тухай')
    address = models.TextField(null=True, blank=True, max_length=1000, verbose_name='Хаяг/Байршил')
    email = models.EmailField(null=True, blank=True, max_length=100, verbose_name='И-Мэйл')
    fax = models.CharField(null=True, blank=True, max_length=100, verbose_name='Факс')
    phone = models.CharField(null=True, blank=True, max_length=100, verbose_name='Оффис утас')
    phone1 = models.CharField(null=True, blank=True, max_length=100, verbose_name='Утас')
    position = models.CharField(null=True, blank=True, max_length=100, verbose_name='GPS өгөгдөл', help_text='47.915305, 106.808653/Уртраг, Өргөрөг')
    fb = models.CharField(null=True, blank=True, max_length=500, verbose_name='Facebook', help_text='Фэйсфүүк холбоос')
    callforpaper = models.ImageField(null=True, blank=True, upload_to="callforpaper", verbose_name='ЭШӨ урилга /зураг/')
    poster = models.ImageField(null=True, blank=True, upload_to="poster", verbose_name='ЭШӨ постер /зураг/')
    ieee = models.FileField(null=True, blank=True, upload_to="ieee", verbose_name='ЭШӨ формат /IEEE файл/')

    def __unicode__(self):
        return str(self.id)
    def __str__(self):
        return str(self.id)

    class Meta:
        verbose_name = "Хурлын тухай үндсэн мэдээлэл"
        verbose_name_plural = "Хурлын тухай үндсэн мэдээлэл"

class PageInfo(models.Model):
    menu = models.ForeignKey(Menu, null=False, blank=False, verbose_name=u'Үндсэн цэс', on_delete=models.CASCADE)
    submenu = ChainedForeignKey(
        SubMenu,
        chained_field="menu",
        chained_model_field="menu",
        show_all=False,
        auto_choose=True,
        verbose_name=u'Дэд цэс'
    )

    more = RichTextField(null=True, blank=True, verbose_name=u'Үндсэн болон дэд цэсний мэдээлэл')

    def __unicode__(self):
        return str(self.submenu)
    def __str__(self):
        return str(self.submenu)

    class Meta:
        verbose_name = "Үндсэн болон дэд цэсний мэдээлэл"
        verbose_name_plural = "Үндсэн болон дэд цэсний мэдээлэл"

