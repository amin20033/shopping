from django.urls import path
from app import views
from django.contrib.auth import views as auth_views
urlpatterns = [
    path('', views.Myhome.as_view(),name="home"),
    path('product-detail/<int:id>/', views.product_detail, name='product-detail'),
    path('cart/', views.cart, name='cart'),
    path("addtocart/<int:id>/",views.add_to_cart,name="add-to-cart"),
    path("addtocart/<int:id>/<str:text>/",views.add_to_cart,name="add-to-cart2"),
    path('profile/', views.profile, name='profile'),
    path('address/', views.address, name='address'),
    path('orders/', views.orders, name='orders'),
    path("plus/<int:id>/",views.plus),
    path("remove/<int:id>",views.remove),
    path("minus/<int:id>/",views.minus),
    path('mobile/', views.mobile, name='mobile'),
    path('mobile/<str:data>/', views.mobile, name='mobilestr'),
    path('laptop/', views.laptop, name='laptop'),
    path('laptop/<str:data>/', views.laptop, name='laptopstr'),
    path('topwear/', views.topwear, name='topwear'),
    path('topwear/<str:data>/', views.topwear, name='topwearstr'),
    path('bottomwear/', views.bottomwear, name='bottomwear'),
    path('bottomwear/<str:data>/', views.bottomwear, name='bottomwearstr'),
    path('login/', views.userlogin, name='login'),
    path('registration/', views.customerregistration, name='customerregistration'),
    path("logout/",views.userlogout),
    path(
        'changepassword/',
        auth_views.PasswordChangeView.as_view(
            template_name='app/changepassword.html',
            
        ),
        name='changepassword'
    ),

    path(
        'changepassword/done/',
        auth_views.PasswordChangeDoneView.as_view(
            template_name='app/changepassword_done.html'
        ),
        name='password_change_done'
    ),
    path('password_reset/',
         auth_views.PasswordResetView.as_view(),
         name='password_reset'),

    path('password_reset/done/',
         auth_views.PasswordResetDoneView.as_view(),
         name='password_reset_done'),

    path('reset/<uidb64>/<token>/',
         auth_views.PasswordResetConfirmView.as_view(),
         name='password_reset_confirm'),

    path('reset/done/',
         auth_views.PasswordResetCompleteView.as_view(),
         name='password_reset_complete'),
    path('verify/', views.verify_payment),

]
