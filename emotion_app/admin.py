from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from .models import EmotionDetection, UserProfile


class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    verbose_name_plural = 'Profile'


class CustomUserAdmin(UserAdmin):
    inlines = (UserProfileInline,)
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'date_joined')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'groups')
    search_fields = ('username', 'email', 'first_name', 'last_name')


@admin.register(EmotionDetection)
class EmotionDetectionAdmin(admin.ModelAdmin):
    list_display = ('user', 'emotion', 'confidence', 'detection_type', 'processing_time', 'timestamp')
    list_filter = ('emotion', 'detection_type', 'timestamp')
    search_fields = ('user__username', 'emotion')
    readonly_fields = ('timestamp',)
    date_hierarchy = 'timestamp'


admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)
