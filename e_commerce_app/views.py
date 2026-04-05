from django.shortcuts import render,redirect
from .models import Products_List,Register_Form,CartDB
# Create your views here.

def register(request):
    message = ''
    try:
        if request.method=='POST':
            name = request.POST.get('name')
            username = request.POST.get('username')
            email = request.POST.get('email')
            phone = request.POST.get('phone')
            password = request.POST.get('password')
            data = Register_Form.objects.create(name=name,username=username,email=email,phone=phone,password=password)
            data.save()
            return redirect('home', {'username':username})
    except:
        message = 'username or email vailid please use different name!'

    return render(request, 'register.html', {'message':message}) 

def login(request):
    message = ''
    if request.method=='POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            if Register_Form.objects.get(username=username,password=password):
                return redirect('home', {'username':username})
        except:
            message = 'Invailid username or password'
    return render(request, 'login.html', {'message':message})        

               

def home(request,username):
    products = Products_List.objects.all()
    return render(request, 'home.html', {'products':products, "username":username})

def cart(request,username,id):
    products = Products_List.objects.get(id=id)
    data = CartDB.objects.create(username=username,productID=products)
    data.save()
    # users = CartDB.objects.all()
    # return render(request, 'add_to_cart.html', {'products':users, 'username':username}) 
    return redirect('home',username=username)

def view_Cart(request,username):
    users = CartDB.objects.filter(username=username)
    return render(request, 'view_Cart.html', {'products':users, 'username':username})  



