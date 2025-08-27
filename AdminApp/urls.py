from django.urls import path
from  AdminApp import views


urlpatterns=[
    path('admin_maindashboard/',views.admin_maindashboard,name="admin_maindashboard"),
    path('add_new_category/',views.add_new_category,name="add_new_category"),
    path('save_new_category/',views.save_new_category,name="save_new_category"),
    path('view_category/',views.view_category,name="view_category"),
    path('edit_added_category/<int:categoryid>/',views.edit_added_category,name="edit_added_category"),
    path('update_added_category/<int:categoryid>/',views.update_added_category,name="update_added_category"),
    path('delete_added_category/<int:categoryid>/',views.delete_added_category,name="delete_added_category"),
    path('add_new_products/',views.add_new_products,name="add_new_products"),
    path('save_new_products/',views.save_new_products,name="save_new_products"),
    path('view_products/',views.view_products,name="view_products"),
    path('edit_added_products/<int:productid>/',views.edit_added_products,name="edit_added_products"),
    path('update_added_products/<int:productid>/',views.update_added_products,name="update_added_products"),
    path('delete_added_products/<int:productid>/',views.delete_added_products,name="delete_added_products"),
    path('admin_login_page/',views.admin_login_page,name="admin_login_page"),
    path('admin_login/',views.admin_login,name="admin_login"),
    path('admin_logout/',views.admin_logout,name="admin_logout"),
    path('user_message_page',views.user_message_page,name="user_message_page"),
    path('delete_user_message/<int:u_contactid>',views.delete_user_message,name="delete_user_message")
]