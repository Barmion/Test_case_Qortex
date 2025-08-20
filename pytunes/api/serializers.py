from rest_framework import serializers

from api.models import Album, AlbumSong, Artist, Song


class AlbumSerializer(serializers.ModelSerializer):
    artist = serializers.SlugRelatedField(
        'name',
        queryset=Artist.objects.all(),
    )

    class Meta:
        model = Album
        fields = (
            'title',
            'release_year',
            'artist',
        )


class ArtistSerializer(serializers.ModelSerializer):

    class Meta:
        model = Artist
        fields = ('name',)


class SongSerializer(serializers.ModelSerializer):

    class Meta:
        model = Song
        fields = ('title',)


class AlbumSongSerializer(serializers.ModelSerializer):
    song = serializers.SlugRelatedField(
        'title',
        queryset=Song.objects.all(),
    )
    album = serializers.SlugRelatedField(
        'title',
        queryset=Album.objects.all(),
    )

    class Meta:
        model = AlbumSong
        fields = (
            'position',
            'song',
            'album',
        )
