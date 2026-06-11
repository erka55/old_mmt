import os
import sys

path = '/var/django/tsendayush/confnew'
if path not in sys.path:
    sys.path.append(path)


os.environ['DJANGO_SETTINGS_MODULE'] = 'confnew.settings'

#import django.core.handlers.wsgi
#application = django.core.handlers.wsgi.WSGIHandler()

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()

#def application(environ, start_response):
#    if environ['mod_wsgi.process_group'] != '':
#        import signal
#        os.kill(os.getpid(), signal.SIGINT)
#    return ["killed"]
