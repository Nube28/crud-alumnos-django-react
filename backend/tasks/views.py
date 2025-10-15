from rest_framework import viewsets
from .serializer import TaskSerializer
from .models import Task

# Create your views here.
# El view sets viene del restframework y se supone esto crea todo el CRUD de datos
class TaskView(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    queryset = Task.objects.all()