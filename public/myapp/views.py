from django.shortcuts import render,redirect
from .models import Login, Registration
from .models import Login,Customer,Manager
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login
from .models import Product
from django.shortcuts import redirect, get_object_or_404, render


def home(request):
     products = Product.objects.all() 
     return render(request, 'home.html', {'products': products})

def admin_home(request):
    return render(request, 'admin_login.html')

def customer_home(request):
    return render(request, 'customer_login.html')

def manager_home(request):
    return render(request, 'manager_login.html')  

def myprofile(request):
    username = request.session.get('username')
    return render(request, 'profile.html', {'username': username})
def orders(request):
    return render(request,'orders.html')
def track(request):
    return render(request,'track.html')
def wish(request):
    return render(request,'wish.html')
def ret(request):
    return render(request,'return.html')
def setting(request):
    return render(request,'settings.html')
def change(request):
    return render(request,'change.html')
def log(request):
    return render(request,'log.html')
def logout_view(request):
    log(request)
    response = redirect('/loginpage/')
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response
def loginpage(request):
    return render(request,'login.html')
def pro(request):
    return render(request,'pro.html')
def cat(request):
    return render(request,'cat.html')
def tshirt(request):
    return render(request,'tshirt.html')
def shirt(request):
    return render(request,'shirt.html')
def jeans(request):
    return render(request,'jeans.html')
def shoe(request):
    return render(request,'shoe.html')
def phone(request):
    return render(request,'phone.html')
def lap(request):
    return render(request,'lap.html')
def head(request):
    return render(request,'head.html')
def wh(request):
    return render(request,'wh.html')
def b(request):
    return render(request,'b.html')
def smart(request):
    return render(request,'sw.html')
def camera(request):
    return render(request,'camera.html')
def game(request):
    return render(request,'game.html')
def shop(request):
    return render(request,'shop.html')
def dis(request):
    return render(request,'dis.html')
def feed(request):
    return render(request,'feed.html')
def send(request):
    return render(request,'send.html')
def search(request):
    query = request.GET.get('q', '').lower()   

    if 'tshirt' in query or 't-shirt' in query:
        return redirect('/tshirt/')

    elif 'shirt' in query:
        return redirect('/shirt/')
    elif 'T-shirt' in query:
        return redirect('/T-shirt/')
    elif 'jeans' in query:
        return redirect('/jeans/')

    elif 'category' in query:
        return redirect('/cat/')

    elif 'shop' in query:
        return redirect('/shop/')

    return redirect('/home/')

def buy(request):
    if request.method == "POST":
        product_id = request.POST.get("product_id")

        print("Product ID:", product_id)  

        product = get_object_or_404(Product, id=product_id)
        feedbacks = Feedback.objects.filter(product=product).order_by('-created_at')

        return render(request, "buy.html", {
            "product": product,
            'feedbacks': feedbacks
        })

    return render(request, "buy.html")


from .models import Product, Feedback

def send(request):
    if request.method == "POST":
        product_id = request.POST.get('product_id')
        product = Product.objects.get(id=product_id)

        name = request.POST.get('name')
        feedback = request.POST.get('feedback')

        Feedback.objects.create(
            product=product,
            name=name,
            message=feedback
        )

        return redirect('/buy/')

    return render(request, 'feed.html')

from django.shortcuts import get_object_or_404, render, redirect

def feedback(request, product_id):
    product = Product.objects.get(id=product_id)

    if request.method == "POST":
        name = request.POST.get("name")
        message = request.POST.get("message")

        Feedback.objects.create(
            product=product,
            name=name,
            message=message
        )

        return redirect('details', product_id=product.id)

    return render(request, 'feed.html', {'product': product})
def details(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    feedbacks = Feedback.objects.filter(product=product)

    return render(request, 'details.html', {
        'product': product,
        'feedbacks': feedbacks
    })
def place(request):
    if request.method == "POST":
        return render(request, 'success.html')



def Login_view(request):
    if request.method == "POST":
        u = request.POST.get("username")
        p = request.POST.get("password")

        user = authenticate(username=u, password=p)

        if user is not None:
            auth_login(request, user)

           
            if user.is_superuser or user.is_staff or getattr(user, 'userType', None) == "admin":
                request.session['lid'] = user.id
                request.session['admin_id'] = user.id
                messages.success(request, "Login successful (admin)")
                return redirect("home") 

            
            elif getattr(user, 'userType', None) == "customer":
                org_obj = Customer.objects.filter(loginid=user).first()
                if org_obj and org_obj.status == "rejected":
                    messages.error(request, "Your account has been blocked by admin.")
                    return redirect("login")
                elif org_obj and org_obj.status == "pending":
                    messages.error(request, "Your account is pending admin approval.")
                    return redirect("login")

                request.session['customer_id'] = user.id
                request.session['lid'] = user.id
                messages.success(request, "Login successful (customer)")
                return redirect("home") 
           
            elif getattr(user, 'userType', None) == "manager":
                request.session['manager_id'] = user.id
                request.session['lid'] = user.id
                messages.success(request, "Login successful (manager)")
                return redirect("home")

            messages.error(request, "User type not allowed or not set.")
            return render(request, "login.html")
        else:
            messages.error(request, "Invalid username or password")
            return render(request, "login.html")

    return render(request, "login.html")

def register_manager(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        n = request.POST.get('name')
        ph = request.POST.get('phone')
        e = request.POST.get('email')
        addr = request.POST.get('address')
        
        if Login.objects.filter(username=u).exists():
            messages.error(request, 'Username already exists')
            return render(request, 'login.html')
            
        user = Login.objects.create_user(username=u, password=p, userType='manager', viewPass=p)
        Manager.objects.create(loginid=user, name=n, phone=ph, email=e, address=addr)
        
        messages.success(request, 'Registration successful. You can now login.')
        return redirect('login')
        
    return render(request, 'login.html')

def registration(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        address = request.POST.get("address")
        phone = request.POST.get("phone")
        password = request.POST.get("password")
        profile_pic = request.FILES.get("profile")
        
        if Login.objects.filter(username=name).exists():
            messages.error(request, f"The username '{name}' is already taken. Please choose another one.")
            return render(request, 'registration.html')   

        user_log = Login.objects.create_user(username=name, email=email, password=password)
        Registration.objects.create(user=user_log, name=name, email=email, address=address, profile_pic=profile_pic)
        
        return redirect('home')
        
    return render(request, 'registration.html')


def cart(request):
    if request.user.is_authenticated:
        cart_key = f'cart_{request.user.id}'
    else:
        cart_key = 'cart_guest'
    cart_session = request.session.get(cart_key, {})
    products = Product.objects.filter(id__in=cart_session.keys())
    
    cart_items = []
    total = 0
    for product in products:
        qty = cart_session.get(str(product.id), 0)
        subtotal = product.price * qty
        total += subtotal
        cart_items.append({
            'product': product,
            'qty': qty,
            'subtotal': subtotal,
        })
    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total,
    })

def add_to_cart(request):
    print("ADD TO CART CALLED")
    print(request.POST)
def add_to_cart(request):
    product_id = request.POST.get('product_id') 
    if not product_id:
        return redirect('/cart/') 
    
    if request.user.is_authenticated:
        cart_key = f'cart_{request.user.id}'
    else:
        cart_key = 'cart_guest'
        
    cart = request.session.get(cart_key, {})
    product_id_str = str(product_id)
    if product_id_str in cart:
        cart[product_id_str] += 1
    else:
        cart[product_id_str] = 1
        
   
    request.session[cart_key] = cart
    request.session.modified = True 
    
    return redirect('/cart/') 

def remove_from_cart(request, product_id):
    if request.user.is_authenticated:
        cart_key = f'cart_{request.user.id}'
    else:
        cart_key = 'cart_guest'
        
    cart = request.session.get(cart_key, {})
    product_id_str = str(product_id)
    
    if product_id_str in cart:
        del cart[product_id_str] 
        
    request.session[cart_key] = cart
    request.session.modified = True
    return redirect('/cart/')


def decrease_cart_qty(request, product_id):
    if request.user.is_authenticated:
        cart_key = f'cart_{request.user.id}'
    else:
        cart_key = 'cart_guest'
        
    cart = request.session.get(cart_key, {})
    product_id_str = str(product_id)
    
    if product_id_str in cart:
        cart[product_id_str] -= 1
        if cart[product_id_str] <= 0:
            del cart[product_id_str]
            
    request.session[cart_key] = cart
    request.session.modified = True
    
    return redirect('/cart/')



