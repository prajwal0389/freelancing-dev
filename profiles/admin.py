from django.contrib import admin
from .models import Profile, Skill, Portfolio

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

class PortfolioInline(admin.TabularInline):
    model = Portfolio
    extra = 1

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'title', 'experience_level', 'hourly_rate', 'available_for_work')
    list_filter = ('experience_level', 'available_for_work', 'skills')
    search_fields = ('user__username', 'title', 'bio')
    filter_horizontal = ('skills',)
    inlines = [PortfolioInline]

@admin.register(Portfolio)
class PortfolioAdmin(admin.ModelAdmin):
    list_display = ('title', 'profile', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('title', 'description', 'profile__user__username')
