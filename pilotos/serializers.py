from rest_framework import serializers
from .models import Piloto, ParticipacionPiloto


class PilotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Piloto
        fields = '__all__'


class ParticipacionPilotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParticipacionPiloto
        fields = '__all__'