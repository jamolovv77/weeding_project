from django.urls import path
from .views import *

urlpatterns = [
    path('', register, name='register'),
    path('invitation/', invitation, name='invitation'),
    path('envelopes/', envelopes, name='envelopes'),
    path('information/', information, name='information'),
    path('response/', response, name='response'),
    path('thank-you/', thank_you, name='thank_you'),
    path('dashboard/', dashboard, name='dashboard'),
]