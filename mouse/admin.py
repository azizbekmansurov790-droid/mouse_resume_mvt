from django.contrib import admin
from .models import About, Person, Contact, Blog, Comment, Subscribe


@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
    list_display = ['title']
    search_fields = ['title', 'description']


@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'instagram', 'facebook', 'telegram']
    search_fields = ['full_name', 'bio']


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'subject', 'created_at']
    list_filter = ['created_at']
    search_fields = ['full_name', 'email', 'subject']
    readonly_fields = ['created_at']


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ['title', 'create_date', 'update_date']
    list_filter = ['create_date', 'update_date']
    search_fields = ['title', 'description']
    readonly_fields = ['create_date', 'update_date']


# @admin.register(Subscribe)
# class SubscribeAdmin(admin.ModelAdmin):
#     list_display = ['email']
#     search_fields = ['email']

admin.site.register(Subscribe)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'blog', 'created_at']
    list_filter = ['created_at', 'blog']
    search_fields = ['full_name', 'comment']
    readonly_fields = ['created_at', 'updated_at']
    fields = ['blog', 'full_name', 'email', 'comment', 'created_at', 'updated_at']