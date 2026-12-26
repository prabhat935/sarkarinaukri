# notifications/admin.py

from django.contrib import admin
from .models import UserPreference, NotificationLog, NotificationTemplate, AlertRule, EmailSubscriber, PushSubscription


# Hidden from the admin (never used; data kept): admin.register(UserPreference)
class UserPreferenceAdmin(admin.ModelAdmin):
    list_display = ('user', 'alert_frequency', 'email_alerts', 'sms_alerts', 'created_at')
    list_filter = ('alert_frequency', 'email_alerts', 'sms_alerts', 'is_verified')
    search_fields = ('user__username', 'user__email', 'phone_number')
    filter_horizontal = ('selected_states', 'selected_categories', 'selected_organizations')


# Hidden from the admin (never used; data kept): admin.register(NotificationLog)
class NotificationLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'channel', 'status', 'subject', 'sent_at', 'created_at')
    list_filter = ('channel', 'status', 'created_at')
    search_fields = ('user__username', 'subject', 'message')
    readonly_fields = ('created_at', 'sent_at')


# Hidden from the admin (never used; data kept): admin.register(NotificationTemplate)
class NotificationTemplateAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description')


# Hidden from the admin (never used; data kept): admin.register(AlertRule)
class AlertRuleAdmin(admin.ModelAdmin):
    list_display = ('name', 'alert_type', 'state', 'exam_category', 'organization', 'is_active')
    list_filter = ('alert_type', 'is_active', 'state', 'exam_category', 'organization')
    search_fields = ('name', 'description')
    filter_horizontal = ('notify_users',)


@admin.register(EmailSubscriber)
class EmailSubscriberAdmin(admin.ModelAdmin):
    list_display = ('email', 'confirmed', 'state', 'qualification', 'last_sent_at', 'created_at')
    list_filter = ('confirmed', 'state')
    search_fields = ('email',)
    readonly_fields = ('token', 'confirmed_at', 'last_sent_at')


@admin.register(PushSubscription)
class PushSubscriptionAdmin(admin.ModelAdmin):
    list_display = ('short_endpoint', 'last_sent_at', 'created_at')
    readonly_fields = ('endpoint', 'p256dh', 'auth', 'last_sent_at')

    def short_endpoint(self, obj):
        return obj.endpoint[:70]
