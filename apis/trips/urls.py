from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProjectViewSet, ProjectPlaceViewSet

router = DefaultRouter()
router.register(r'projects', ProjectViewSet, basename='project')

urlpatterns = [
    path('', include(router.urls)),
    path('projects/<uuid:project_pk>/places/', ProjectPlaceViewSet.as_view(
        {'get': 'list', 'post': 'create'}),
         name='project-places-list'),
    path('projects/<uuid:project_pk>/places/<uuid:pk>/',
         ProjectPlaceViewSet.as_view(
             {'get': 'retrieve', 'put': 'update', 'patch': 'partial_update',
              'delete': 'destroy'}),
         name='project-places-detail'),
]
