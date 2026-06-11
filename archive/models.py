# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import os
import datetime
from django.db import models
from django.conf import settings
from ckeditor.fields import RichTextField
from smart_selects.db_fields import ChainedForeignKey, ChainedManyToManyField, GroupedForeignKey

def replace_name_oldpaper(instance, filename):
    today = datetime.datetime.now()
    dir_name = 'old_paper/' + str(today.year) + '/'
    return upload_name(dir_name, filename)

def upload_name(dir_name, filename):
    file_root, file_ext = os.path.splitext(filename)
    file_root = str(datetime.datetime.now())
    name = os.path.join(dir_name, file_root + file_ext.lower())
    return name

class Conf(models.Model):
    published_year = models.CharField(null=True, blank=True, max_length=100, verbose_name='Хурал зохиосон он')
    name = models.CharField(null=False, blank=False, max_length=500, verbose_name=u'Хурлын нэр')
    is_show = models.BooleanField(default=True, verbose_name='Харагдах эсэх')
    conf_order = models.IntegerField(null=True, blank=True, verbose_name='Харагдах дараалал')
    def __unicode__(self):
        return str(self.name)
    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "ММТ хурлын нэр"
        verbose_name_plural = "ММТ хурлын нэр"

class ConfSection(models.Model):
    conf = models.ForeignKey(Conf, null=True, blank=True, related_name="conf", verbose_name='Хурлын нэр', on_delete=models.CASCADE)
    name = models.CharField(null=True, blank=False,max_length=500, verbose_name=u'Салбар хуралдааны нэр')
    is_show = models.BooleanField(default=True, verbose_name='Харагдах эсэх')
    def __unicode__(self):
        return str(self.name)
    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Салбар хуралдааны нэр"
        verbose_name_plural = "Салбар хуралдааны нэр"

# Create your models here.
class Archive(models.Model):
    conf = models.ForeignKey(Conf, null=True, blank=True, verbose_name='Хурлын нэр', on_delete=models.CASCADE)
    confSection = ChainedForeignKey(ConfSection,
                                 chained_field='conf',
                                 chained_model_field='conf',
                                 show_all=False,
                                 auto_choose=True,
                                 verbose_name='Салбар хуралдааны нэр')
    title = RichTextField(null=True, blank=True, verbose_name=u'ЭШӨ -ийн сэдэв')
    authors = RichTextField(null=True, blank=True, verbose_name=u'ЭШӨ -ийн зохиогчид')
    paper = models.FileField(null=False, blank=False, upload_to=replace_name_oldpaper, verbose_name='ЭШӨ -ийн файл')

    def __unicode__(self):
        return str(self.id)
    def __str__(self):
        return str(self.id)

    class Meta:
        verbose_name = "ЭШӨ -ийг архивт бүртгэх"
        verbose_name_plural = "ЭШӨ -ийг архивт бүртгэх"
