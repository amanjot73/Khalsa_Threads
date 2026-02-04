from django.shortcuts import*
from django.contrib import messages
from django.core.mail import send_mail
from KhalsaThreads import settings
# Create your views here.
from .models import*
from itertools import*
import random

def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')
        users.objects.create(
            username=username,
            password = password,
            email = email
        )
        # messages.success(request, "✅ Registered!")
        send_mail(
            subject = "Welcome to the world of Turban & Accessories",
            message= f'Hello {username}, Thanks for registering with us',
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[email],
            fail_silently=False
        )
        messages.success(request, "✅ Registration successful! Please log in.!")

        return redirect('/')
    return render(request,'register.html')
       
    # return render(request, 'register.html')
def login(request):
    if request.method =='POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        # email = request.POST.get('email')
        k = users.objects.filter(
            username=username,
            password = password,
            # email=email
        )
        if k.exists():
            return redirect('/')
        else:
            return render(request,'login.html',{
                'error':"INVALID CREDENTIALS"
            })
    return render(request,'login.html')
def index(request):
    # messages.success(request, "TEST MESSAGE")
    return render(request,'index.html')
def turban_cloth(request):
    return render(request,'turban-cloth.html')
def order_form(request):
    if request.method == "POST":
        orders.objects.create(
            product_name = "turban",
            color=request.POST.get("color"),
            name=request.POST.get("name"),
            phone=request.POST.get("phone"),
            city=request.POST.get("city"),
            types=request.POST.get("types"),
            length=request.POST.get("length"),
            pincode=request.POST.get("pincode"),
            price = request.POST.get('price')
        )
        messages.success(request,message='Order Placed')
        return redirect("/")

    # GET request (show form)
    color = request.GET.get("color")
    return render(request, "order_form.html", {"color": color})
def my_orders(request):
    j = orders.objects.all()
    k = orders2.objects.all()
    all_order = list(chain(j,k))
    return render(request,'my_orders.html',{
        'ao':all_order
    })
def accessories(request):
    return render(request,'accessories.html')
def order_form2(request):
    if request.method == 'POST':
        orders2.objects.create(
            product_name = request.POST.get('product_name'),
            name=request.POST.get("name"),
            phone=request.POST.get("phone"),
            city=request.POST.get("city"),
            pincode=request.POST.get("pincode"),
            price = request.POST.get('price')
        )
        return redirect('index')
    return render(request,'order_form2.html')
def admin_login(request):
    if request.method == "POST":
        u = request.POST.get("u")
        p = request.POST.get("p")

        # hard-coded admin credentials
        if u == "jot" and p == "jot":
            request.session["is_admin"] = True
            return redirect("index")
        else:
            return render(request, "admin.html", {
                "error": "Invalid admin credentials"
            })

    return render(request, "admin.html")
def admin_orders(request):
    j = orders.objects.all()
    k = orders2.objects.all()
    all_order2 = list(chain(j,k))
    return render(request,'admin_orders.html',{
        'ao2':all_order2
    })
    # return render(request, "admin_orders.html")
def about(request):
    return render(request,'about.html')
def generate_otp():
    otp = ""
    for i in range(6):
        otp+= str(random.randint(0,9))
    return otp
def send_otp(request):
    if request.method == 'POST':
        email = request.POST['email']
        u = users.objects.get(email=email)
        if u:
            otpp2 = generate_otp()
            u.otpp = otpp2
            u.save()
            send_mail(
                subject="Your Otp for login",
                message=f'Hi {u.username}, you OTP is {otpp2}',
                from_email= settings.EMAIL_HOST_USER,
                recipient_list=[email],
                fail_silently=False,
            )
            return render(request,'verify.html')
        return render(request,'otp')
    return redirect('index')
def otp(request):
    return render(request,'otp.html')
def verify(request):
    otpp = request.POST['otpp']
    if request.method == 'POST':
        u = users.objects.filter(otpp=otpp)
        if u:
            return redirect('/')
        return render(request,'otp')
    return render(request,'/')