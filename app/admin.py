from django.contrib import admin

# Register your models here.
from app.models import *
class CustomViewWebpage(admin.ModelAdmin):
    list_display=['topic_name','name','url','pk']
    list_display_links=['url']
    list_editable=['name']
    list_filter=['topic_name']
    list_per_page=2
    search_fields=['name']
class CustomViewAccessRecord(admin.ModelAdmin):
    list_display=['name','author','date']


admin.site.site_header='Django'
admin.site.site_title='Ramya'
admin.site.index_title='Palle'

admin.site.register(Topic)
admin.site.register(Webpage,CustomViewWebpage)
admin.site.register(AccessRecord,CustomViewAccessRecord)