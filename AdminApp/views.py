from django.shortcuts import render,redirect
from AdminApp.models import categoryDB,productDB
from django.core.files.storage import FileSystemStorage
from django.utils.datastructures import MultiValueDictKeyError
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
from django.contrib import messages
from WebApp.models import contactDB
# Create your views here.

def admin_maindashboard(request):
    categories=categoryDB.objects.count()
    products=productDB.objects.count()
    return render(request,"Admin_Dashboard.html",{'categories':categories,'products':products})
def add_new_category(request):
    return render(request,"Add_New_Category.html")
def save_new_category(request):
    if request.method == "POST":
        category_name=request.POST.get("categoryname")
        category_description=request.POST.get("description")
        category_image=request.FILES['categoryimage']
        category=categoryDB(Category_Name=category_name,
                            Category_Description=category_description,
                            Category_Image=category_image)
        category.save()
        messages.success(request,"Category Added Successfully")
        return redirect(add_new_category)
def view_category(request):
    category=categoryDB.objects.all()
    return render(request,"View_Category.html",{'category':category})
def edit_added_category(request,categoryid):
    category=categoryDB.objects.get(id=categoryid)
    return render(request,"Edit_Added_Category.html",{'category':category})
def update_added_category(request,categoryid):
    if request.method == "POST":
        category_name=request.POST.get("categoryname")
        category_description=request.POST.get("description")
        try:
            category_image=request.FILES['categoryimage']
            fs= FileSystemStorage()
            file=fs.save(category_image.name,category_image)
        except MultiValueDictKeyError:
            file=categoryDB.objects.get(id=categoryid).Category_Image
        categoryDB.objects.filter(id=categoryid).update(Category_Name=category_name,
                            Category_Description=category_description,
                            Category_Image=file)
        messages.success(request,"Category Updated Succesfully.")
        return redirect(view_category)
def delete_added_category(request,categoryid):
    category=categoryDB.objects.filter(id=categoryid)
    category.delete()
    messages.warning(request,"Category Deleted Successfully.")
    return redirect(view_category)




#============================Product Page==================================#

def add_new_products(request):
    category=categoryDB.objects.all()
    return render(request,"Add_New_Products.html",{'category':category})
def save_new_products(request):
    if request.method == "POST":
        category_name = request.POST.get("category_name")
        product_name = request.POST.get("productname")
        product_description = request.POST.get("product_description")
        product_price = request.POST.get("price")
        product_image = request.FILES['productimage']
        product =productDB(CategoryName=category_name,
                           Product_Name=product_name,
                           Product_Description=product_description,
                           Product_Price=product_price,
                           Product_Image=product_image)
        product.save()
        messages.success(request, "Product Added Successfully.")
        return redirect(add_new_products)
def view_products(request):
    products=productDB.objects.all()
    return render(request,"View_Products.html",{'products':products})
def edit_added_products(request,productid):
    product=productDB.objects.get(id=productid)
    category=categoryDB.objects.all()
    return render(request,"Edit_Added_Products.html",{'product':product,'category':category})
def update_added_products(request,productid):
    if request.method == "POST":
        category_name = request.POST.get("category_name")
        product_name = request.POST.get("productname")
        product_description = request.POST.get("product_description")
        product_price = request.POST.get("price")
        try:
            product_image=request.FILES['productimage']
            fs=FileSystemStorage()
            file=fs.save(product_image.name,product_image)
        except MultiValueDictKeyError:
            file=productDB.objects.get(id=productid).Product_Image
        productDB.objects.filter(id=productid).update(
                            CategoryName=category_name,
                            Product_Name=product_name,
                            Product_Description=product_description,
                            Product_Price=product_price,
                            Product_Image=file)
        messages.success(request, "Product Updated Successfully.")
        return redirect(view_products)
def delete_added_products(request,productid):
    product=productDB.objects.filter(id=productid)
    product.delete()
    messages.warning(request, "Product Deleted Successfully.")
    return redirect(view_products)

def admin_login_page(request):
    return render(request,"Admin_Login_Page.html")
def admin_login(request):
    if request.method == "POST":
        uname=request.POST.get('username')
        pswd=request.POST.get('password')
        if User.objects.filter(username__contains=uname).exists():
            x=authenticate(username=uname,password=pswd)
            if x is not None:
                login(request,x)
                request.session['username']=uname
                request.session['password']=pswd
                messages.success(request, "Welcome To Admin Dashboard")
                return redirect(admin_maindashboard)
            else:
                messages.warning(request, "Invaild Username/Password.")
                return redirect(admin_login_page)
        else:
            messages.warning(request, "User Not Found.")
            return redirect(admin_login_page)
def admin_logout(request):
    del request.session['username']
    del request.session['password']
    return redirect(admin_login_page)
def user_message_page(request):
    message=contactDB.objects.all()
    return render(request,"View_User_Message_Page.html",{'message':message})
def delete_user_message(request,u_contactid):
    message=contactDB.objects.filter(id=u_contactid)
    message.delete()
    return redirect(user_message_page)


