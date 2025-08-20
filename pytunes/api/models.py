from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils import timezone


class Artist(models.Model):
    """Модель исполнителя."""
    name = models.CharField(
        max_length=255,
        unique=True,
        verbose_name='Имя исполнителя',
    )

    class Meta:
        verbose_name = 'исполнитель'
        verbose_name_plural = 'Исполнители'
        ordering = ('name',)

    def __str__(self):
        return self.name


class Album(models.Model):
    """Модель альбома."""
    title = models.CharField(
        max_length=255,
        unique=True,
        verbose_name='Название альбома',
    )
    artist = models.ForeignKey(
        Artist,
        on_delete=models.CASCADE,
        verbose_name='Имя исполнителя',
        related_name='albums',
    )
    release_year = models.PositiveSmallIntegerField(
        verbose_name='Год выпуска',
        validators=[
            MinValueValidator(
                1900,
                message='Год не может быть меньше 1900.',
            ),
            MaxValueValidator(
                timezone.now().year,
                message='Год не может быть больше текущего.'
            ),
        ],
    )

    class Meta:
        verbose_name = 'альбом'
        verbose_name_plural = 'Альбомы'
        ordering = ('title', 'release_year',)

    def __str__(self):
        return f'{self.title}, {self.release_year}'


class Song(models.Model):
    """Модель песни."""
    title = models.CharField(
        max_length=255,
        unique=True,
        verbose_name='Название песни',
    )

    class Meta:
        verbose_name = 'песня'
        verbose_name_plural = 'Песни'

    def __str__(self):
        return self.title


class AlbumSong(models.Model):
    """Модель для связи альбома и песен."""
    song = models.ForeignKey(
        Song,
        on_delete=models.CASCADE,
        verbose_name='Песня',
        related_name='albums',
    )
    album = models.ForeignKey(
        Album,
        on_delete=models.CASCADE,
        verbose_name='Альбом',
        related_name='songs',
    )
    position = models.PositiveSmallIntegerField(
        verbose_name='Номер песни в альбоме',
        validators=[
            MaxValueValidator(
                100,
                message='В альбоме не может быть больше 100 песен.'
            ),
        ],
    )

    class Meta:
        verbose_name = 'альбом с песнями'
        verbose_name_plural = 'Альбомы с песнями'
        unique_together = (
            ('album', 'song',),
            ('album', 'position',),
        )
        ordering = ('album', 'position',)

    def __str__(self):
        return f'{self.position}. {self.song} ({self.album})'
