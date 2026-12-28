from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import RegisterView, WorkspaceViewSet, ClientViewSet, QuoteViewSet, JobViewSet,VoiceToQuoteView,ApproveQuoteView

router = DefaultRouter()
router.register('workspaces', WorkspaceViewSet, basename='workspace')
router.register('clients', ClientViewSet, basename='client')
router.register('quotes', QuoteViewSet, basename='quote')
router.register('jobs', JobViewSet, basename='job')

urlpatterns = [
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('quotes/voice-generate/', VoiceToQuoteView.as_view(), name='voice-to-quote'),
    path('quotes/<int:pk>/approve/', ApproveQuoteView.as_view(), name='approve-quote'),
    path('', include(router.urls)),
]