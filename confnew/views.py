# -*-coding: utf-8 -*-
from django.shortcuts import render
from reference.models import Title, Type, Menu, SubMenu, Topic, PaperType, Slides
from web.models import Info, PageInfo, Subscribe, Attendance, UploadPaper
from archive.models import Archive, ConfSection, Conf
from django.contrib import messages
from django.core.files.storage import FileSystemStorage
from django.core.mail import send_mail
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login
from django.http import HttpResponseRedirect, HttpResponse

def home(request):
    menus = Menu.objects.filter(is_show=True)
    about = Info.objects.latest('id')
    archive_list = Conf.objects.filter(is_show=True).order_by('-published_year')
    slides = Slides.objects.filter(is_show=True).order_by('slide_order')
    return render(request, 'home.html', {
        'menus': menus,
        'about': about,
        'archive_list': archive_list,
        'slides': slides,
    })

def archive(request, year):
    menus = Menu.objects.filter(is_show=True)
    about = Info.objects.latest('id')
    archive_list = Conf.objects.filter(is_show=True).order_by('-published_year')
    slides = Slides.objects.filter(is_show=True).order_by('slide_order')
    try:
        name = Conf.objects.get(published_year=year)
        conf = ConfSection.objects.filter(conf__published_year=year)
    except:
        old_papers = None

    return render(request, 'archive.html', {
        'menus': menus,
        'about': about,
        'name': name.name,
        'confs': conf,
        'archive_list': archive_list,
        'slides': slides,
    })

def edit_paper(request, id):
    if not request.user.id:
        return HttpResponseRedirect('/')

    if request.method == 'POST':
        if request.user.id:
            try:
                topic = request.POST['topic']
                type = request.POST['type']
                title = request.POST['title']
                file = request.FILES['file']

                fs = FileSystemStorage('/var/django/tsendayush/confnew/static/upload/paper_pdf/')
                import os
                name, extension = os.path.splitext(file.name)
                file.name = u'uplaod_file' + str(request.user.id) + extension
                filename = fs.save(file.name, file)
                uploaded_file_url = fs.url(filename)

                save_paper = UploadPaper.objects.get(id=id)
                save_paper.user_id = request.user.id
                save_paper.topic_id = topic
                save_paper.type_id = type
                save_paper.title = title
                save_paper.pdf = 'paper_pdf/'+uploaded_file_url
                save_paper.save()
                messages.add_message(request, messages.SUCCESS, 'Өгүүлэл амжилттай засагдлаа.')
                return HttpResponseRedirect('/callpaper/submissionpaper/')
            except:
                messages.add_message(request, messages.WARNING, 'Өгүүлэл засахад алдаа гарлаа.')
                return HttpResponseRedirect('/editpaper/'+id+'/')
        else:
            HttpResponseRedirect('/')
    else:
        menus = Menu.objects.filter(is_show=True)
        about = Info.objects.latest('id')
        type = PaperType.objects.all();
        topic = Topic.objects.all();

        if request.user.is_superuser:
            papers = UploadPaper.objects.all()
        else:
            papers = UploadPaper.objects.filter(user_id=request.user.id)

        paper_edit = UploadPaper.objects.get(id=id)

        return render(request, 'edit.html', {
            'menus': menus,
            'about': about,
            'type': type,
            'topic': topic,
            'papers': papers,
            'paper': paper_edit,
        })

def paper(request):
    if not request.user.id:
        return HttpResponseRedirect('/')

    if request.method == 'POST':
        if request.user.id:
            try:
                topic = request.POST['topic']
                type = request.POST['type']
                title = request.POST['title']
                file = request.FILES['file']

                fs = FileSystemStorage('/var/django/tsendayush/confnew/static/upload/paper_pdf/')
                import os
                name, extension = os.path.splitext(file.name)
                file.name = u'uplaod_file'+str(request.user.id)+extension
                filename = fs.save(file.name, file)
                uploaded_file_url = fs.url(filename)

                save_paper = UploadPaper()
                save_paper.user_id = request.user.id
                save_paper.topic_id = topic
                save_paper.type_id = type
                save_paper.title = title
                save_paper.pdf = 'paper_pdf/'+uploaded_file_url
                save_paper.save()
                messages.add_message(request, messages.SUCCESS, 'Өгүүлэл амжилттай илгээгдлээ.')
                return HttpResponseRedirect('/callpaper/submissionpaper/')
            except:
                messages.add_message(request, messages.WARNING, 'Өгүүлэл илгээхэд алдаа гарлаа.')
                return HttpResponseRedirect('/callpaper/submissionpaper/')
        else:
            HttpResponseRedirect('/')

    menus = Menu.objects.filter(is_show=True)
    about = Info.objects.latest('id')
    type = PaperType.objects.all();
    topic = Topic.objects.all();
    archive_list = Conf.objects.filter(is_show=True).order_by('-published_year')
    slides = Slides.objects.filter(is_show=True).order_by('slide_order')
    if request.user.is_superuser:
        papers = UploadPaper.objects.all()
    else:
        papers = UploadPaper.objects.filter(user_id=request.user.id)
    return render(request, 'upload.html', {
        'menus': menus,
        'about': about,
        'type': type,
        'topic': topic,
        'papers': papers,
        'archive_list': archive_list,
        'slides': slides,
    })

def delete(request, id):
    if not request.user.id:
        return HttpResponseRedirect('/')

    if request.method == 'GET':
        check = UploadPaper.objects.get(id=id)
        check.delete()
        messages.add_message(request, messages.SUCCESS, 'ЭШӨ амжилттай устгагдлааа')
        return HttpResponseRedirect('/callpaper/submissionpaper/')

def email(request):
    if request.method == 'POST':
        email = request.POST['email']
        if email != '':
            form = Subscribe()
            if Subscribe.objects.filter(email__icontains=email.strip()):
                return HttpResponse(u'Таны ' + email + u' хаяг бүртгэлтэй байна.')
            else:
                form.email = email
                form.is_send = True
                form.save()
                return HttpResponse(u'Таны ' + email + u' хаяг бүртгэгдлээ.')

def sendemail(request):
    if request.method == 'POST':
        try:
            about = Info.objects.latest('id')
            name = request.POST['name']
            email = request.POST['email']
            message = request.POST['text']
            subject = "www.mmt.edu.mn сайтаас мэдээ ирлээ"
            message = name + u' хэрэглэгчээс дараах зурвас ирсэн байна:\n\n' + message
            from_email = email
            to_email = about.email
            to_list_email = [to_email]
            send_mail(subject, message, from_email, to_list_email, fail_silently=True)
        except:
            return HttpResponse(u'Э-мэйл илгээхэд алдаа гарлаа.')
        return HttpResponse(u'Таны Э-мэйл амжилттай илгээгдлээ.')

def contact(request):
    menus = Menu.objects.filter(is_show=True)
    about = Info.objects.latest('id')
    archive_list = Conf.objects.filter(is_show=True).order_by('-published_year')
    return render(request, 'contact.html', {
        'menus': menus,
        'about': about,
        'archive_list': archive_list,
    })

def info(request, menu, sub_menu):
    menus = Menu.objects.filter(is_show=True)
    about = Info.objects.latest('id')
    archive_list = Conf.objects.filter(is_show=True).order_by('-published_year')
    slides = Slides.objects.filter(is_show=True).order_by('slide_order')
    try:
        menu_id = Menu.objects.get(menu_url=menu)
        submenu_id = SubMenu.objects.get(menu_url=sub_menu)
        info = PageInfo.objects.get(menu_id=menu_id.id, submenu_id=submenu_id.id)
    except:
        info = None

    return render(request, 'info.html', {
        'menus': menus,
        'about': about,
        'info': info,
        'archive_list': archive_list,
        'slides': slides,
    })

def register(request):
    if request.method == "POST":
        try:
            role = request.POST['role'];
            topic = request.POST['topic'];
            title = request.POST['title'];
            lastName = request.POST['lastName'];
            firstName = request.POST['firstName'];
            email = request.POST['email'];
            organization = request.POST['organization'];
            department = request.POST['department'];
            address = request.POST['address'];
            password = request.POST['password'];
            password_conf = request.POST['password_conf'];
            success = 1
        except:
            success = None

        if success != None:
            if password == password_conf:
                if User.objects.filter(username=email).count() > 0:
                    messages.add_message(request, messages.WARNING, 'Таны е-майл хаяг бүртгэлтэй байна.')
                else:
                    new_user = User.objects.create_user(username=email, first_name=firstName.upper(),last_name=lastName.upper(), password=password)
                    new_user.is_staff = False
                    new_user.is_active = True
                    new_user.save()

                    member = Attendance()
                    member.user_id = new_user.id
                    member.topic_id = topic
                    member.role_id = role
                    member.title_id = title
                    member.organization = organization
                    member.department = department
                    member.address = address
                    member.save()

                    messages.add_message(request, messages.SUCCESS, 'Мэдээлэл амжилттай бүртгэгдлээ.')
                    return HttpResponseRedirect('/register/')
            else:
                messages.add_message(request, messages.WARNING,'Нууц үгийн баталгаажилт буруу байна.')
        else:
            messages.add_message(request, messages.WARNING, 'Мэдээлэл бүртгэхэд алдаа гарлаа.')
            return HttpResponseRedirect('/register/')
        return HttpResponseRedirect('/register/')
    else:
        menus = Menu.objects.filter(is_show=True)
        about = Info.objects.latest('id')
        title = Title.objects.all();
        type = Type.objects.all();
        topic = Topic.objects.all();
        archive_list = Conf.objects.filter(is_show=True).order_by('-published_year')
        slides = Slides.objects.filter(is_show=True).order_by('slide_order')
        return render(request, 'registration.html', {
            'menus': menus,
            'about': about,
            'title': title,
            'type': type,
            'topic': topic,
            'archive_list': archive_list,
            'slides': slides,
        })

def login(request):
    if 'email' in request.POST:
        email = request.POST['email']
        password = request.POST['password']

        user1 = authenticate(username=email, password=password)

        try:
            Attendance.objects.get(user=user1)
            is_log = Attendance.objects.get(user=user1)
            is_log = is_log.role_id
        except:
            is_log = 1

        if is_log == 1:
            if user1 is not None:
                auth_login(request, user1)
                return HttpResponseRedirect('/callpaper/submissionpaper/')
            else:
                messages.add_message(request, messages.WARNING, 'Нууц үг эсвэл нэвтрэх нэр буруу байна.')
                return HttpResponseRedirect('/login/')
        else:
            messages.add_message(request, messages.WARNING, 'Та хурал сонирхогчоор бүртгүүлсэн байна.')
            return HttpResponseRedirect('/login/')

    else:
        menus = Menu.objects.filter(is_show=True)
        about = Info.objects.latest('id')

        return render(request, 'login.html', {
            'menus': menus,
            'about': about,
        })
def logout (request):
    from django.contrib.auth import logout
    logout(request)
    return HttpResponseRedirect('/')
