from django.urls import include, path
from rest_framework import routers

from api.views import (
    AlbumSongViewSet,
    AlbumViewSet,
    ArtistViewSet,
    SongViewSet,
)

router = routers.DefaultRouter()
router.register(
    'albums_with_songs',
    AlbumSongViewSet,
    basename='albums_with_songs'
)
router.register('albums', AlbumViewSet, basename='albums')
router.register('artists', ArtistViewSet, basename='artists')
router.register('songs', SongViewSet, basename='songs')


urlpatterns = [
    path('', include(router.urls)),
]
