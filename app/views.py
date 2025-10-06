from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from app.models import *
def insert_Topic(request):
    tn=input('enter the topic_name')
    TO=Topic.objects.get_or_create(topic_name=tn)
    if TO[1]:
        return HttpResponse('Topic is created')
    else:
        return HttpResponse('Topic is already exit')


# def insert_Webpage(request):
#     tn=input('enter the topic_name')
#     TO=Topic.objects.get(topic_name=tn)
#     na=input('enter the name')
#     ul=input('enter the url')
#     TWO=Webpage.objects.get_or_create(topic_name=TO,name=na,url=ul)
#     if TWO[1]:
#         return HttpResponse('Webpage is created')
#     else:
#         return HttpResponse('Webpage is alredy exit')
    
def insert_Webpage(request):
    tn=input('enter the topic_name')
    TO=Topic.objects.filter(topic_name=tn)
    if TO:
        TO=TO[0]
        na=input('enter the name')
        ul=input('enter the url')
        TWO=Webpage.objects.get_or_create(topic_name=TO,name=na,url=ul)
        if TWO[1]:
            return HttpResponse('Webpage is created')
        else:
            return HttpResponse('Webpage is alredy exit')
    else:
        return HttpResponse('Topic is not exit')