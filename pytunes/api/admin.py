from django.contrib import admin

from api.models import Album, AlbumSong, Artist, Song


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'release_year',
        'artist',
    )
    search_fields = (
        'title',
        'artist__name',
    )
    list_filter = (
        'release_year',
    )
    empty_value_display = '-пусто-'


@admin.register(AlbumSong)
class AlbumSongAdmin(admin.ModelAdmin):
    list_display = (
        'album',
        'position',
        'song',
    )
    search_fields = (
        'album__title',
        'song__title',
    )
    list_filter = (
        'position',
    )
    empty_value_display = '-пусто-'


@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    list_display = (
        'name',
    )
    search_fields = (
        'name',
    )


@admin.register(Song)
class SongAdmin(admin.ModelAdmin):
    list_display = (
        'title',
    )
    search_fields = (
        'title',
    )
