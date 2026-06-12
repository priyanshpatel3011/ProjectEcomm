from django.contrib.auth.models import User
from django.shortcuts import render,redirect
from django.contrib.auth import  authenticate,login,logout
from django.contrib import messages


from food.models import Category
from food.models import Order
from food.models import Checkout
from food.models import Product
from food.models import Cart

# Create your views here.



def a_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        # user_obj = User.objects.filter(username=username)
        # if not user_obj.exists():
        #     messages.error(request, "Account not found")
        #     return HttpResponseRedirect(request.META.get('HTTP_REFERER'))

        user_obj = authenticate(username=username, password=password)
        print(user_obj)

        if user_obj is not None:
            login(request, user_obj)
            return redirect('/index_s/')

        else:
            messages.error(request, "Invalid credentials")
            return redirect('/a_login/')

    return render(request, 'a_login.html')


def a_signout(request):
    logout(request)
    return redirect('/a_login/')


def chart(request):
    return render(request,'charts/charts.html')


def sparkline(request):
    return render(request,"charts/sparkline.html")






def categories(request):
    a= Category.objects.all()
    return render(request,"category.html",{'a':a})

def Add_c(request):
    if request.method=="POST":
        k = request.POST['cat_name']
        c_c=Category.objects.create(cat_name=k)
    return render(request,"Add_c.html")

def cat_update(request,id):
    cu=Category.objects.get(id=id)
    if request.method=="POST":
        k = request.POST['cat_name']
        cu.cat_name=k
        cu.save()
        return redirect("/categories")
    return render(request,"cat_update.html",{'cu':cu})


def cat_delete(request,id):
    c1 = Category.objects.get(id=id)
    c1.delete()
    return redirect('/categories')




def product(request):
    p=Product.objects.all()
    return render(request,"product.html",{'p':p})

def Add_p(request):
    if request.method=="POST":
        n=request.POST['name']
        c=request.POST['category']
        p=request.POST['price']
        q=request.POST['quantity']
        d=request.POST['description']
        i=request.FILES['image']


        cat=Category.objects.get(cat_name=c)
        Product.objects.create( cat=cat,name=n,price=p,quantity=q,description=d,image=i)
        return redirect('/product')

    c1_cat=Category.objects.all()

    return render(request,"Add_p.html",{'c1_cat':c1_cat})

def p_update(request,id):
    pu=Product.objects.get(id=id)
    ca = Category.objects.all()  # Fetch all categories

    if request.method=="POST":
        n = request.POST['name']
        c = request.POST['category']
        p = request.POST['price']
        q = request.POST['quantity']
        d = request.POST['description']
        i = request.FILES['image']

        cat=Category.objects.get(cat_name=c)

        pu.name=n
        pu.cat=cat
        pu.price=p
        pu.quantity=q
        pu.description=d
        pu.image=i
        pu.save()

        return redirect("/product")
    return render(request,"p_update.html",{"pu": pu, "ca": ca})


def p_delete(request,id):
    p1=Product.objects.get(id=id)
    p1.delete()
    return redirect("/product")

def cart_s(request):
    c=Cart.objects.all()
    return render(request,"cart_s.html",{'c':c})




def tables(request):
    b=Order.objects.all()
    return render(request,"tables.html",{'b':b})

def datatables(request):
    d=Checkout.objects.all()
    return render(request,"datatables.html",{'d':d})








def profile(request):
    return render(request,"profile.html")

def index_s(request):
    c=Category.objects.all().count()
    p=Product.objects.all().count()
    o=Order.objects.all().count()
    d=Checkout.objects.all().count()
    u=User.objects.all().count()

    context={
        "c":c,
        "p":p,
        "o":o,
        "d":d,
        "u":u,
    }
    return render(request,'index2.html',context)

