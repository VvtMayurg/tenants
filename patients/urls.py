from rest_framework.routers import DefaultRouter
from .views import PatientViewSet, MedicationViewSet, AllergyViewSet

router = DefaultRouter()
router.register(r'patients', PatientViewSet, basename='patient')
router.register(r'medications', MedicationViewSet, basename='medication')
router.register(r'allergies', AllergyViewSet, basename='allergy')

urlpatterns = router.urls
