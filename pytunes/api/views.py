from rest_framework import viewsets
from rest_framework.filters import SearchFilter

from api.models import Album, AlbumSong, Artist, Song
from api.serializers import (
    AlbumSerializer,
    AlbumSongSerializer,
    ArtistSerializer,
    SongSerializer,
)


class AlbumViewSet(viewsets.ModelViewSet):
    queryset = Album.objects.select_related('artist')
    serializer_class = AlbumSerializer
    filter_backends = [SearchFilter,]
    search_fields = ['title', 'artist__name',]


class AlbumSongViewSet(viewsets.ModelViewSet):
    queryset = AlbumSong.objects.select_related('album', 'song')
    serializer_class = AlbumSongSerializer
    filter_backends = [SearchFilter,]
    search_fields = ['album__title', 'song__title',]


class ArtistViewSet(viewsets.ModelViewSet):
    queryset = Artist.objects.all()
    serializer_class = ArtistSerializer
    filter_backends = [SearchFilter,]
    search_fields = ['name',]


class SongViewSet(viewsets.ModelViewSet):
    queryset = Song.objects.all()
    serializer_class = SongSerializer
    filter_backends = [SearchFilter,]
    search_fields = ['title',]
