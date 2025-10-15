from rest_framework import serializers
from .models import Task

#Este es el serializer, el que va a decir como se debe mandar a Json cada modelo
class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        #esta forma es para decir exactamente que tablas quieres que se manden
        #fields = ('id', 'title', 'description', 'done')

        #y esta es para mandar todos de una
        fields = '__all__'