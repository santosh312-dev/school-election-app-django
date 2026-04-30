from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('vote/prefects/', views.prefects_vote, name='prefects_vote'),
    path('vote/red-house/', views.red_house_vote, name='red_house_vote'),
    path('vote/green-house/', views.green_house_vote, name='green_house_vote'),
    path('vote/blue-house/', views.blue_house_vote, name='blue_house_vote'),
    path('vote/yellow-house/', views.yellow_house_vote, name='yellow_house_vote'),
    # path('vote/middle-block/', views.middle_block_vote, name='middle_block_vote'),

    path('vote/', views.cast_vote, name='cast_vote'),

    path('vote/yellow-house-middle-block/', views.yellow_house_middle_block_vote, name='yellow_house_middle_block_vote'),
    path('vote/red-house-middle-block/', views.red_house_middle_block_vote, name='red_house_middle_block_vote'),
    path('vote/green-house-middle-block/', views.green_house_middle_block_vote, name='green_house_middle_block_vote'),
    path('vote/blue-house-middle-block/', views.blue_house_middle_block_vote, name='blue_house_middle_block_vote'),

    path('middle-home/', views.middle_home, name='middle_home'),

    path('election_result/',views.election_result,name='election_result'),
    
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)