from django.urls import path
from WebApp import views

urlpatterns=[
    path('',views.home_page,name="Home"),
    path('Products/',views.products_page,name="Products"),
    path('View_Product/<int:productid>/',views.single_product_page,name="View_Product"),
    path('Filtered_Products/<cat_name>/',views.filtered_product_page,name="Filtered_Products"),
    path('About/',views.about_page,name="About"),
    path('Contact/',views.contact_page,name="Contact"),
    path('User_Registration/',views.user_registration_page,name="User_Registration"),
    path('save_user_registration/',views.save_user_registration,name="save_user_registration"),
    path('User_Login/',views.user_login,name="User_Login"),
    path('User_Logout/',views.user_logout,name="User_Logout"),
    path('save_contact_page/',views.save_contact_page,name="save_contact_page"),
    path('cart_page/',views.cart_page,name="cart_page"),
    path('save_to_cart/',views.save_to_cart,name="save_to_cart"),
    path('update_cart_quantity/<int:item_id>/',views.update_cart_quantity,name="update_cart_quantity"),
    path('delete_cart_item/<int:item_id>',views.delete_cart_item,name="delete_cart_item"),
    path('checkout_page/',views.checkout_page,name="checkout_page"),
    path('save_checkout_details/',views.save_checkout_details,name="save_checkout_details"),
    path('payment_page/',views.payment_page,name="payment_page")

]