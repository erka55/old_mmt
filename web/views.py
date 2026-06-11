# -*-coding: utf-8 -*-
from django.shortcuts import render
from reference.models import Title, Country, Menu
from web.models import MailList, Welcome, CreateConfrence
from django.http import HttpResponseRedirect

def email(request):
    titles = Title.objects.all()
    countries = Country.objects.all()
    if request.method == 'POST':
        title = request.POST['title']
        firstname = request.POST['firstname']
        surname = request.POST['lastname']
        organisation = request.POST['organisation']
        department = request.POST.get('department', '')
        email = request.POST['email']
        phone = request.POST['phone']
        fax = request.POST.get('fax', '')
        mobile = request.POST.get('mobile', '')
        website = request.POST.get('website')
        address = request.POST['address']
        city = request.POST['city']
        postcode = request.POST.get('postcode')
        country = request.POST['country']

        form = MailList()

        title_id = titles.get(id=int(title))
        country_id = countries.get(id=int(country))
        form.title = title_id
        form.firstname = firstname
        form.surname = surname
        form.organization = organisation
        form.department = department
        form.email = email
        form.phone = phone
        form.fax = fax
        form.mobile = mobile
        form.web = website
        form.address = address
        form.city = city
        form.postcode = postcode
        form.country = country_id

        form.save()

    return HttpResponseRedirect('/maillist/')