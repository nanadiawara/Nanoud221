from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('login/<str:role>/', views.login_role, name='login_role'),
    path('dashboard/medecin/', views.dashboard_medecin, name='dashboard_medecin'),
    path('dashboard/infirmier/', views.dashboard_infirmier, name='dashboard_infirmier'),
    path('dashboard/laborantin/', views.dashboard_laborantin, name='dashboard_laborantin'),
    path('dashboard/administratif/', views.dashboard_administratif, name='dashboard_administratif'),
    path('dashboard/receptionniste/', views.dashboard_receptionniste, name='dashboard_receptionniste'),
    path('deconnexion/', views.deconnexion, name='deconnexion'),
]