from django.urls import path, re_path, include
from django_bro_tables import views
from django.contrib.auth.decorators import login_required

from rest_framework import routers

router = routers.DefaultRouter()
router.register(r'regex', views.RegexViewSet)
router.register(r'regexentry', views.RegexEntryViewSet)

router.register(r'table', views.TableViewSet,'bro_table')

urlpatterns = [
    path('api/regex/<int:pk>/', views.RegexDetailView.as_view(), name='regex-detail'),
    re_path(r'api/regex/csv/(?P<name>\S+)\.csv$', views.RegexFlat.as_view(), name='regex-csv'),
    re_path(r'api/table/flat/(?P<name>\S+)\.csv$', views.TableFlat.as_view(), name='bro_table-csv'),
    path('api/', include(router.urls)),
    path('tables', login_required(views.TableList.as_view()), name='tables-list'),
]
