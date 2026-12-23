from django.contrib import admin
from django.contrib.auth.models import Group
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.html import format_html

from .models import Category, Comment, Location, Post, User

admin.site.unregister(User)


def short_text_html(text, limit=50):
    if not text:
        return '-пусто-'
    if len(text) <= limit:
        return text
    short = text[:limit] + '...'
    return format_html(
        '<span class="short-text" data-full="{}">{}</span>',
        text,
        short
    )


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    change_list_template = 'admin/change_list.html'
    list_display = ('id', 'username', 'email', 'first_name',
                    'last_name', 'posts_count')
    search_fields = ('username', 'email')
    list_filter = ('username', 'email')
    list_display_links = ('username', 'id')
    list_per_page = 10
    fieldsets = (
        (None, {'fields': ('username', 'email', 'password')}),
        ('Личная информация', {'fields': ('first_name', 'last_name')})
    )

    @admin.display(description='Постов у пользователя')
    def posts_count(self, obj):
        return obj.posts.count()


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    change_list_template = 'admin/change_list.html'
    search_fields = ('text', )
    list_display = ('id', 'title', 'author', 'short_text', 'category',
                    'pub_date', 'location', 'is_published', 'created_at')
    list_display_links = ('title',)
    list_editable = ('category', 'is_published', 'location')
    list_filter = ('created_at', )
    list_per_page = 10
    empty_value_display = '-пусто-'
    actions = ['make_published', 'make_hidden']

    @admin.display(description='Текст')
    def short_text(self, obj):
        return short_text_html(obj.text, 50)

    @admin.action(description='Опубликовать выбранные посты')
    def make_published(self, request, queryset):
        queryset.update(is_published=True)

    @admin.action(description='Скрыть выбранные посты')
    def make_hidden(self, request, queryset):
        queryset.update(is_published=False)

    class Media:
        js = ('admin/js/short_text.js',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    change_list_template = 'admin/change_list.html'
    search_fields = ('title', )
    list_display = ('pk', 'title', 'short_description', 'slug',
                    'is_published', 'created_at')
    list_editable = ('slug', 'is_published')
    list_filter = ('created_at', )
    list_per_page = 10
    empty_value_display = '-пусто-'
    actions = ['make_published', 'make_hidden']

    @admin.display(description='Описание')
    def short_description(self, obj):
        return short_text_html(obj.description, 50)

    @admin.action(description='Опубликовать выбранные категории')
    def make_published(self, request, queryset):
        queryset.update(is_published=True)

    @admin.action(description='Скрыть выбранные категории')
    def make_hidden(self, request, queryset):
        queryset.update(is_published=False)

    class Media:
        js = ('admin/js/short_text.js',)


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    change_list_template = 'admin/change_list.html'
    search_fields = ('name', )
    list_display = ('pk', 'name', 'is_published', 'created_at')
    list_editable = ('is_published', )
    list_filter = ('created_at', )
    list_per_page = 10
    empty_value_display = '-пусто-'
    actions = ['make_published', 'make_hidden']

    @admin.action(description='Опубликовать выбранные местоположения')
    def make_published(self, request, queryset):
        queryset.update(is_published=True)

    @admin.action(description='Скрыть выбранные местоположения')
    def make_hidden(self, request, queryset):
        queryset.update(is_published=False)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    change_list_template = 'admin/change_list.html'
    search_fields = ('text', )
    list_display = ('id', 'short_text', 'author', 'post', 'created_at')
    list_filter = ('created_at', )
    list_per_page = 10
    empty_value_display = '-пусто-'

    @admin.display(description='Текст комментария')
    def short_text(self, obj):
        return short_text_html(obj.text, 50)

    class Media:
        js = ('admin/js/short_text.js',)


admin.site.unregister(Group)
