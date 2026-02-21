
from django.urls import path
from .views import *

urlpatterns = [
    path('', index,name='home'),
    path('services/<category_id>/',categor_service,name='service_category'),
    path('service/<pk>/',service_by),
    path('mechanic/<mechanic_id>/',mechanic_info),
    path('service_add/',create_service),
    path('service_category_add/',create_servicecategory),
    path('mechanic_add/',create_mechanic),

    ]
