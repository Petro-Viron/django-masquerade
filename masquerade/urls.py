from django.urls import re_path
from masquerade import views

urlpatterns = [
    re_path(r'^mask/$', views.mask, name='start_masquerading'),
    re_path(r'^unmask/$', views.unmask, name='stop_masquerading'),
]
