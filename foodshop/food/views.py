import razorpay
from django.conf import settings
from django.contrib.auth import authenticate, login as auth_login, logout
from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import transaction

from food.models import Category, Product, Cart, CartItem, Order, OrderItem, Contact

def home(request):
    f = Product.objects.filter(is_published=True)
    return render(request, 'index.html', {'f': f})

def signup(request):
    if request.method == "POST":
        username = request.POST.get('username')
        fname = request.POST.get('fname')
        lname = request.POST.get('lname')
        email = request.POST.get('email')
        pass1 = request.POST.get('pass1')
        pass2 = request.POST.get('pass2')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return redirect('/signup/')

        if pass1 != pass2:
            messages.error(request, "Passwords do not match.")
            return redirect('/signup/')

        user = User.objects.create_user(username, email, pass1)
        user.first_name = fname
        user.last_name = lname
        user.save()
        messages.success(request, "Account successfully created.")
        return redirect('/login/')
    return render(request, 'signup.html')

def login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        pass1 = request.POST.get('pass1')

        user = authenticate(username=username, password=pass1)
        if user is not None:
            auth_login(request, user)
            return redirect('/')
        else:
            messages.error(request, "Invalid credentials.")
            return redirect("/login/")
    return render(request, "login.html")

def signout(request):
    logout(request)
    return redirect('/')

def search(request):
    query = request.GET.get('search', '')
    if query:
        p = Product.objects.filter(name__icontains=query, is_published=True)
    else:
        p = Product.objects.filter(is_published=True)
    return render(request, 'search.html', {"p": p})

def shop(request):
    categories = Category.objects.all()
    if request.method == "POST" and request.user.is_superuser:
        n = request.POST['name']
        q = request.POST['quantity']
        p = request.POST['price']
        d = request.POST['description']
        c = request.POST['category']
        i = request.FILES.get('image')

        cat = Category.objects.get(cat_name=c)
        Product.objects.create(cat=cat, name=n, image=i, quantity=q, price=p, description=d, is_published=True)
        return redirect('/')
    return render(request, 'shop.html', {'categories': categories})

def read(request):
    categories = Category.objects.all()
    pro = Product.objects.filter(is_published=True)
    return render(request, 'read.html', {'categories': categories, 'pro': pro})

def show(request, id):
    categories = Category.objects.all()
    cid = get_object_or_404(Category, id=id)
    pro = Product.objects.filter(cat=cid, is_published=True)
    return render(request, 'read.html', {'categories': categories, 'pro': pro})

def buy(request, id):
    categories = Category.objects.all()
    pro = Product.objects.filter(id=id)
    return render(request, 'buy.html', {'categories': categories, 'pro': pro})

def get_or_create_cart(user):
    cart, created = Cart.objects.get_or_create(user=user)
    return cart

def cart(request, id):
    if not request.user.is_authenticated:
        return redirect('/login/')
    user = request.user
    product = get_object_or_404(Product, id=id)
    cart = get_or_create_cart(user)
    
    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    
    return redirect("/show_cart/")

def show_cart(request):
    if not request.user.is_authenticated:
        return redirect('/login/')
    cart = get_or_create_cart(request.user)
    items = cart.items.all()
    total = sum(item.total_price for item in items)
    
    return render(request, "cart.html", {"items": items, "total": total})

def remove(request, id):
    if not request.user.is_authenticated:
        return redirect('/login/')
    CartItem.objects.filter(id=id, cart__user=request.user).delete()
    return redirect('/show_cart/')

def quantity(request, id):
    if not request.user.is_authenticated:
        return redirect('/login/')
    if request.method == "POST":
        qty = int(request.POST.get("quantity", 1))
        item = get_object_or_404(CartItem, id=id, cart__user=request.user)
        if qty <= 0:
            item.delete()
        else:
            item.quantity = qty
            item.save()
    return redirect('/show_cart/')

def checkout(request):
    if not request.user.is_authenticated:
        return redirect('/login/')
    
    cart = get_or_create_cart(request.user)
    items = cart.items.all()
    if not items.exists():
        return redirect('/show_cart/')
        
    total_price = sum(item.total_price for item in items)

    if request.method == "POST":
        n = request.POST.get('name')
        e = request.POST.get('email')
        a = request.POST.get('address')
        c = request.POST.get('number')
        pay = request.POST.get('payment_method', 'COD')

        with transaction.atomic():
            order = Order.objects.create(
                user=request.user,
                name=n,
                email=e,
                address=a,
                phone_number=c,
                total_amount=total_price,
                payment_method=pay.upper(),
            )
            
            for item in items:
                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    product_name=item.product.name,
                    price=item.product.price,
                    quantity=item.quantity
                )
                if item.product.quantity >= item.quantity:
                    item.product.quantity -= item.quantity
                else:
                    item.product.quantity = 0
                item.product.save()
            
            cart.delete()

        if pay.lower() == 'razorpay':
            try:
                client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
                payment = client.order.create({
                    'amount': total_price * 100,
                    'currency': 'INR',
                    'payment_capture': 1
                })
                order.razorpay_order_id = payment['id']
                order.save()
                return render(request, 'checkout.html', {
                    'total_amount': total_price,
                    'order_id': payment['id'],
                    'razorpay_key': settings.RAZORPAY_KEY_ID,
                    'currency': 'INR',
                    'is_razorpay_checkout': True
                })
            except Exception as e:
                messages.error(request, "Payment gateway failed.")
                return redirect('/order/')

        return redirect('/order/')

    try:
        client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
        payment = client.order.create({
            'amount': total_price * 100,
            'currency': 'INR',
            'payment_capture': 1
        })
    except Exception as e:
        payment = None

    return render(request, 'checkout.html', {
        'items': items,
        'total_amount': total_price,
        'payment': payment,
        'is_razorpay_checkout': False
    })

def order(request):
    if not request.user.is_authenticated:
        return redirect('/login/')
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'order.html', {'orders': orders})

def fruit(request):
    f = Product.objects.filter(is_published=True)
    return render(request, 'fruit.html', {'f': f})

def tst(request):
    return render(request, 'data.html')

def service(request):
    return render(request, 'service.html')

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('Name')
        phone_number = request.POST.get('Phone Number')
        email = request.POST.get('Email')
        message = request.POST.get('Message')

        Contact.objects.create(
            name=name,
            phone_number=phone_number,
            email=email,
            message=message
        )
        return redirect('/')
    return render(request, 'contact.html')
