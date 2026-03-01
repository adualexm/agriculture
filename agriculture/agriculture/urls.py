
from django.contrib import admin
from django.urls import path
from agri.views import home,detail,about,conatct
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home,name='home'),
    path('detail/<int:farm_id>/',detail,name='detail'),
    path('about/',about,name='about'),
    path('contact/',conatct,name='conatct')
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)