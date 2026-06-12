
from django.contrib.auth import  authenticate,login as auth_user, logout
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib import messages
from django.template import loader

import razorpay


from food.models import Category
from food.models import Product
from food.models import Cart
from food.models import Checkout
from food.models import Order
from food.models import Contact



# Create your views here.

def home(request):
    f=Product.objects.filter(is_published=True)
    context={
        'f':f
    }
    return render(request,'index.html',context)


def signup(request):

    if request.method == "POST":
        username = request.POST['username']
        fname = request.POST['fname']
        lname = request.POST['lname']
        email = request.POST['email']
        pass1 = request.POST['pass1']
        pass2 = request.POST['pass2']

        if User.objects.filter(username=username):
            return redirect('/')


        if pass1 != pass2:
            messages.error(request,"password is not match")


        user=User.objects.create_user(username,email,pass1)
        user.first_name=fname
        user.last_name=lname

        user.save()

        messages.success(request,"Your account is successfully created.")

        return redirect('/login')
    return render(request,'signup.html')


def login(request):
    if request.method=="POST":
        username=request.POST["username"]
        pass1=request.POST['pass1']

        user=authenticate(username=username,password=pass1)
        if user is not None:
            auth_user(request,user)
            return render(request,'index.html',{'user':user})
        else:
            return redirect("/")
    return render(request,"login.html")


def signout(request):
    logout(request)
    return redirect('/')



def search(request):
    fruit = request.GET.get('search', '')

    if fruit:
        p = Product.objects.filter(name__startswith=fruit)
    else:
        p = Product.objects.all()

    context={
        "p":p,
    }

    return render(request, 'search.html', context)






def shop(request):
    if request.method=="POST":
        n = request.POST['name']
        q = request.POST['quantity']
        p = request.POST['price']
        d = request.POST['description']
        c = request.POST['category']
        i = request.FILES['image']

        cat=Category.objects.get(cat_name=c)
        Product.objects.create(cat=cat,name=n,image=i,quantity=q,price=p,description=d)

        return redirect('/')
    categories = Category.objects.all()
    return render(request, 'shop.html', {'c1': categories})


def read(request):
    categories = Category.objects.all()
    pro = Product.objects.all()

    context = {
        'categories': categories,
        'pro':pro

    }
    return render(request,'read.html',context)


def show(request,id):
    categories=Category.objects.all()
    cid=Category.objects.get(id=id)
    pro=Product.objects.filter(cat=cid)

    return render(request, 'read.html', {'categories':categories,'pro':pro})


def buy(request,id):
    categories=Category.objects.all()
    pro=Product.objects.filter(id=id)

    context={
        'categories':categories,
        'pro':pro
    }

    return render(request,'buy.html',context)





def cart(request,id):
    user=request.user
    i=Product.objects.get(id=id)
    try:
        c_item=Cart.objects.get(cart_item=i,user=user)
        c_item.quantity += 1
        c_item.total_price = c_item.price * c_item.quantity
        c_item.save()
    except:
        Cart.objects.create(
            cart_item=i,
            name=i.name,
            image=i.image,
            price=i.price,
            quantity=1,
            total_price=i.price * 1,
            user=user
        )
    return redirect("/show_cart/")

def show_cart(request):
    user=request.user
    fid=Cart.objects.filter(user=user)
    f_data={}

    for i in fid:
        k = i.cart_item
        if k in f_data:
            f_data[k] += i.quantity
        else:
            f_data[k]=i.quantity
    total = sum (y.price * y.quantity for y in fid)
    amount=total

    context={
        "fid":fid,
        "total":total,
        "amount":amount,
        "f_data":f_data
    }

    return render(request,"cart.html",context)

def remove(request,id):
    b=Cart.objects.filter(id=id)
    b.delete()
    return redirect('/show_cart')



def quantity(request,id):
    a=Cart.objects.get(id=id)
    quantity=request.POST["quantity"]
    if a.quantity == 0:
        a.delete()
        return redirect('/show_cart')
    else:
        a.quantity=quantity
        a.total_price=a.price * int(a.quantity)
        a.save()
        return redirect('/show_cart')





def checkout(request):
    if request.method == "POST":
        n = request.POST.get('name')
        e = request.POST.get('email')
        a = request.POST.get('address')
        c = request.POST.get('number')
        pay = request.POST.get('payment_method')

        ab = Cart.objects.filter(user=request.user)
        total_price = sum(y.price * y.quantity for y in ab)

        if pay == 'razorpay':
            client = razorpay.Client(auth=('rzp_test_ytoQRUzHn3jtXL', 'Sc3eDMyJEuNfGzcf5r5eWiLz'))
            paise = total_price * 100
            payment = client.order.create({
                'amount': paise,
                'currency': 'INR',
                'payment_capture': 1
            })
            check = Checkout.objects.create(
                status='pending',
                user=request.user,
                name=n,
                email=e,
                address=a,
                numbers=c,
                total_amount=total_price,
                payment_method="RAZORPAY",
                razorpay_order_id=payment['id']
            )
            Order.objects.create(
                user=request.user,
                name=n,
                email=e,
                address=a,
                numbers=c,
                total_amount=total_price
            )
            ab.delete()
            context = {
                'ab': ab,
                'total_amount': total_price,
                'order': payment['id'],
                'razorpay_key': 'rzp_test_ytoQRUzHn3jtXL',
                'currency': 'INR'
            }
            return render(request, 'checkout.html', context)

        elif pay == 'COD':
            Checkout.objects.create(
                status='pending',
                user=request.user,
                name=n,
                email=e,
                address=a,
                numbers=c,
                total_amount=total_price,
                payment_method="COD",
            )
            Order.objects.create(
                user=request.user,
                name=n,
                email=e,
                address=a,
                numbers=c,
                total_amount=total_price
            )
            ab.delete()
            return redirect('/show_cart')

    ab = Cart.objects.filter(user=request.user)
    total_price = sum(y.price * y.quantity for y in ab)

    client = razorpay.Client(auth=('rzp_test_ytoQRUzHn3jtXL', 'Sc3eDMyJEuNfGzcf5r5eWiLz'))
    payment = client.order.create({
        'amount': total_price * 100,
        'currency': 'INR',
        'payment_capture': 1
    })

    context = {
        'ab': ab,
        'total_amount': total_price,
        'payment': payment,
    }

    return render(request,'checkout.html',context)

def order(request):
    o=Checkout.objects.filter(user=request.user)
    context={
        'o':o,
    }
    return render(request,'order.html',context)


def fruit(request):
    f = Product.objects.filter(is_published=True)
    context = {
        'f': f
    }
    return render(request,'fruit.html',context)



def tst(request):
    data=Order.objects.values_list('name')
    d=loader.get_template('data.html')
    context={
        'data':data
    }
    return render(request,'data.html',context)









def service(request):
    return render(request,'service.html')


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
    return render(request,'contact.html')
