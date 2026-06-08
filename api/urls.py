from rest_framework.routers import DefaultRouter
from .views import ReceitaViewSet, DespesaViewSet

router = DefaultRouter()

router.register(r'receitas', ReceitaViewSet)
router.register(r'despesas', DespesaViewSet)

urlpatterns = router.urls