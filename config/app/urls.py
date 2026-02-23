
from django.urls import path
from .views import *

urlpatterns = [
    path('', index,name='home'),
    path('services/<category_id>/',categor_service,name='service_category'),
    path('service/<pk>/',service_detail,name='service_detail'),
    path('mechanic/<mechanic_id>/',mechanic_info,name='mechanic_detail'),

    path('service-add/',create_service,name='service_add'),
    path('service-category-add/',create_servicecategory,name='service_category_add'),
    path('mechanic-add/',create_mechanic,name='mechanic_add'),

    path('service-update/<int:pk>/',update_service,name='update_service'),
    path('service-category-update/<int:pk>/',update_servicecategory,name='update_service_category'),
    path('mechanic-update/<int:pk>/',update_mechanic,name='update_mechanic'),

    path('service-delete/<int:pk>/',delete_service,name='delete_service'),
    path('service-category-category-delete/<int:pk>/',delete_servicecategory,name='delete_servicecategory'),
    path('mechanic-delete/<int:pk>/',delete_mechanic,name='delete_mechanic')
    ]
