from rest_framework import serializers
from .models import Genre, Director, Movie, Comment


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id', 'name']


class DirectorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['id', 'name', 'country']


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id', 'movie', 'author', 'text', 'score', 'created']
        read_only_fields = ['created']


class MovieSerializer(serializers.ModelSerializer):
    genre_id = serializers.PrimaryKeyRelatedField(
        queryset=Genre.objects.all(), write_only=True)
    director_id = serializers.PrimaryKeyRelatedField(
        queryset=Director.objects.all(), write_only=True)

    class Meta:
        model = Movie
        fields = ['id', 'name', 'info', 'year', 'genre', 'director', 'created',
                  'genre_id', 'director_id']
        depth = 1

    def create(self, validated_data):
        genre = validated_data.pop('genre_id')
        director = validated_data.pop('director_id')
        return Movie.objects.create(genre=genre, director=director, **validated_data)

    def update(self, instance, validated_data):
        instance.genre = validated_data.pop('genre_id', instance.genre)
        instance.director = validated_data.pop('director_id', instance.director)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance