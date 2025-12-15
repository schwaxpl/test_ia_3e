from django.contrib import admin
from .models import Game, Player, News, Match


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'neon_color']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ['gamertag', 'real_name', 'role', 'game', 'joined_date']
    list_filter = ['game', 'role']
    search_fields = ['gamertag', 'real_name']
    date_hierarchy = 'joined_date'


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['title', 'game', 'author', 'published_date']
    list_filter = ['game', 'published_date']
    search_fields = ['title', 'content']
    date_hierarchy = 'published_date'


@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ['__str__', 'game', 'match_date', 'status', 'score_us', 'score_them']
    list_filter = ['game', 'status', 'match_date']
    search_fields = ['opponent', 'tournament']
    date_hierarchy = 'match_date'
