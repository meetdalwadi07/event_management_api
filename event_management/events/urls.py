from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EventViewSet, RSVPViewSet

router = DefaultRouter()
router.register('events', EventViewSet)
router.register('rsvp', RSVPViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
