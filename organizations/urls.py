from rest_framework.routers import DefaultRouter
from .views import OrganizationViewSet, DomainViewSet

router = DefaultRouter()
router.register(r"organizations", OrganizationViewSet, basename="organization")
router.register(r"domains", DomainViewSet, basename="domain")

urlpatterns = router.urls
