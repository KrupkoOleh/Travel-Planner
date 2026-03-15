from rest_framework import viewsets, status, serializers
from rest_framework.response import Response
from trips.models import Project, ProjectPlace
from .serializers import ProjectSerializer, ProjectPlaceSerializer


class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all().prefetch_related('places')
    serializer_class = ProjectSerializer

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        if instance.places.filter(is_visited=True).exists():
            return Response(
                {"error": "Cannot delete a project with visited places."},
                status=status.HTTP_400_BAD_REQUEST
            )
        return super().destroy(request, *args, **kwargs)


class ProjectPlaceViewSet(viewsets.ModelViewSet):
    queryset = ProjectPlace.objects.all()
    serializer_class = ProjectPlaceSerializer

    def get_queryset(self):
        return self.queryset.filter(project_id=self.kwargs.get('project_pk'))

    def perform_create(self, serializer):
        project = Project.objects.get(pk=self.kwargs.get('project_pk'))

        if project.places.count() >= 10:
            raise serializers.ValidationError(
                "Maximum 10 places reached for this project."
            )

        serializer.save(project=project)
