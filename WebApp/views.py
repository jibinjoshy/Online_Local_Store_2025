from django.contrib.messages.context_processors import messages
from django.shortcuts import render,redirect
from AdminApp.models import categoryDB,productDB
from WebApp.models import registrationDB,contactDB,cartDB,checkoutDB
from django.contrib import messages
from WebApp.decorators import session_login_required
import razorpay

# Create your views here.
def home_page(request):
    categories=categoryDB.objects.all()
    cart_total = 0
    username = request.session.get('Username')
    if username:
        cart_total = cartDB.objects.filter(Username=username).count()
    return render(request,"Home.html",{'categories':categories,'cart_total':cart_total})
def products_page(request):
    categories = categoryDB.objects.all()
    cart_total = 0
    username = request.session.get('Username')
    if username:
        cart_total = cartDB.objects.filter(Username=username).count()
    products=productDB.objects.all()
    return render(request,'Products_Page.html',{'products':products,'categories':categories,'cart_total':cart_total})
def single_product_page(request,productid):
    categories = categoryDB.objects.all()
    cart_total = 0
    username = request.session.get('Username')
    if username:
        cart_total = cartDB.objects.filter(Username=username).count()
    products=productDB.objects.get(id=productid)
    return render(request,"Single_Product_Page.html",{'products':products,'categories':categories,'cart_total':cart_total})
def filtered_product_page(request,cat_name):
    categories = categoryDB.objects.all()
    cart_total = 0
    username = request.session.get('Username')
    if username:
        cart_total = cartDB.objects.filter(Username=username).count()
    products=productDB.objects.filter(CategoryName=cat_name)
    return render(request,"Filtered_Products_Page.html",{'products':products,'categories':categories,'cart_total':cart_total})
def about_page(request):
    categories = categoryDB.objects.all()
    cart_total = 0
    username = request.session.get('Username')
    if username:
        cart_total = cartDB.objects.filter(Username=username).count()
    return render(request,"About_Page.html",{'categories':categories,'cart_total':cart_total})
def contact_page(request):
    categories = categoryDB.objects.all()
    cart_total = 0
    username = request.session.get('Username')
    if username:
        cart_total = cartDB.objects.filter(Username=username).count()
    return render(request,"Contact_Page.html",{'categories':categories,'cart_total':cart_total})
def save_contact_page(request):
    if request.method == "POST" :
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        subject=request.POST.get('subject')
        message=request.POST.get('message')
        contact=contactDB(Name=name,Email=email,Phone=phone,Subject=subject,Message=message)
        contact.save()
        return redirect(contact_page)
def user_registration_page(request):
    return render(request,"User_Registration_Page.html")
def save_user_registration(request):
    if request.method == "POST" :
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')
        register=registrationDB(Username=username,Email=email,Password=password,Confirm_Password=confirm_password)
        if registrationDB.objects.filter(Username=username).exists():
            messages.error(request,"Username Already Exist.")
            return redirect(user_registration_page)
        elif registrationDB.objects.filter(Email=email).exists():
            messages.error(request,"Email Already Exist.")
            return redirect(user_registration_page)
        else:
            register.save()
            return redirect(user_registration_page)
def user_login(request):
    if request.method == "POST":
        uname=request.POST.get('username')
        pswd=request.POST.get('password')
        if registrationDB.objects.filter(Username=uname,Password=pswd).exists():
            request.session['Username']=uname
            request.session['Password']=pswd
            return redirect(home_page)
        else:
            return redirect(user_registration_page)
    else:
        return redirect(user_registration_page)
def user_logout(request):
    del request.session['Username']
    del request.session['Password']
    return redirect(home_page)
def cart_page(request):
    categories = categoryDB.objects.all()
    cart_total = 0
    username = request.session.get('Username')
    if username:
        cart_total = cartDB.objects.filter(Username=username).count()
    data=cartDB.objects.filter(Username=request.session['Username'])
    sub_total=0
    delivery_charge=0
    total_amount=0
    data=cartDB.objects.filter(Username=request.session['Username'])
    for i in data:
        sub_total += i.Total_Price
        if sub_total > 500:
            delivery_charge = 50
        else :
            delivery_charge = 100
        total_amount=sub_total + delivery_charge
    return render(request,"Cart_Page.html",{'data':data,'categories':categories,
                                            'cart_total':cart_total,
                                            'sub_total':sub_total,
                                            'delivery_charge':delivery_charge,
                                            'total_amount':total_amount})
@session_login_required
def save_to_cart(request):
    if request.method == "POST":
        quantity = int(request.POST.get('quantity'))
        price = int(request.POST.get('price'))
        total_price = int(request.POST.get('totalprice'))
        product_name = request.POST.get('productname')
        username = request.POST.get('username')

        #Get all cart items for user and product
        existing_cart_items = cartDB.objects.filter(Username=username, Product_Name=product_name)
        if existing_cart_items.exists():
            #merge quantities if duplicates found
            cart_item = existing_cart_items.first()
            total_quantity=cart_item.Quantity + quantity
            cart_item.Quantity=total_quantity
            cart_item.Total_Price=cart_item.Quantity * cart_item.Price
            cart_item.save()
            #delete other duplicates entries if any
            if existing_cart_items.count()>1:
                existing_cart_items.exclude(id=cart_item.id).delete()
        else:
            # if not exist, add as new cart item
            product = productDB.objects.filter(product_name=product_name).first()
            image = product.Product_Image if product else None

            cart = cartDB(
                Username=username,
                Product_Name=product_name,
                Quantity=quantity,
                Price=price,
                Total_Price=total_price,
                Product_Images=image
            )
            cart.save()

        return redirect(cart_page)
@session_login_required
def update_cart_quantity(request,item_id):
    if request.method == "POST":
        qty=request.POST.get('action')
        try:
            cart_item=cartDB.objects.get(id=item_id)
            if qty == "increase":
                cart_item.Quantity += 1
            elif qty == "decrease":
                if cart_item.Quantity > 1:
                    cart_item.Quantity -= 1
                else:
                    cart_item.delete()   #Remove from cart if quantity  reaches 0
                    return redirect(cart_page)

            cart_item.Total_Price = cart_item.Quantity * cart_item.Price
            cart_item.save()
        except cartDB.DoesNotExist:
            pass
    return redirect(cart_page)
def delete_cart_item(request,item_id):
    data=cartDB.objects.filter(id=item_id)
    data.delete()
    return redirect(cart_page)
def checkout_page(request):
    categories = categoryDB.objects.all()
    cart_total = 0
    username = request.session.get('Username')
    if username:
        cart_total = cartDB.objects.filter(Username=username).count()
    sub_total = 0
    delivery_charge = 0
    total_amount = 0
    data = cartDB.objects.filter(Username=request.session['Username'])
    for i in data:
        sub_total += i.Total_Price
        if sub_total > 500:
            delivery_charge = 50
        else:
            delivery_charge = 100
        total_amount = sub_total + delivery_charge
    return render(request,"Checkout_Page.html",{'categories':categories,'cart_total':cart_total,
                                            'sub_total':sub_total,
                                            'delivery_charge':delivery_charge,
                                            'total_amount':total_amount,'data':data})

def save_checkout_details(request):
    if request.method == "POST":
        customer_name=request.POST.get('name')
        customer_email=request.POST.get('email')
        customer_phone=request.POST.get('phone')
        customer_place=request.POST.get('place')
        customer_pincode=request.POST.get('pincode')
        customer_address=request.POST.get('address')
        total_amount=request.POST.get('totalamount')
        checkout=checkoutDB(Customer_Name=customer_name,
                            Customer_Email=customer_email,
                            Customer_Phone=customer_phone,
                            Customer_Place=customer_place,
                            Customer_PinCode=customer_pincode,
                            Customer_Address=customer_address,
                            Total_Amount=total_amount)
        checkout.save()
        return redirect(payment_page)
def payment_page(request):
    categories = categoryDB.objects.all()
    cart_total = 0
    username = request.session.get('Username')
    if username:
        cart_total = cartDB.objects.filter(Username=username).count()

    #Adding details for payment
    #Retrive the data from checkoutDB with the specified id

    customer=checkoutDB.objects.order_by('-id').first()
    #Get the amount of the specified customer
    payy = customer.Total_Amount
    amount = int(payy * 100)
    payy_str = str(amount)

    if request.method == "POST":
        order_currency = 'INR'
        client=razorpay.Client(auth=('rzp_test_0ib0jPwwZ7I1lT', 'VjHNO5zKeKxz8PYe7VnzwxMR'))
        payment=client.order.create({'amount':amount,'currency':order_currency})
    return render(request,"Payment_Page.html",{'cart_total':cart_total,'payy_str':payy_str})




