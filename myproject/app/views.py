from django.shortcuts import render,redirect
from django.views import View
from app.models import Product,OrderPlaced,Cart,Customer,Payment
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import JsonResponse
from django.contrib.auth import login,logout,authenticate
from app.forms import ProfileForm
from app.models import Customer
from django.contrib.auth.decorators import login_required
import razorpay
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponseBadRequest

client = razorpay.Client(auth=(settings.RAZORPAY_ID, settings.RAZORPAY_SECRET))
class Myhome(View):
 def get(self,request):
  mobile=Product.objects.filter(category="M")
  laptop=Product.objects.filter(category="L")
  topwear=Product.objects.filter(category="TW")
  bottomwear=Product.objects.filter(category="BW")
  return render(request,"app/home.html",{"mobile":mobile,"laptop":laptop,"topwear":topwear,"bottomwear":bottomwear})
  

def product_detail(request,id):
 if request.user.is_authenticated:
  cart=Cart.objects.filter(user=request.user,product=id)
  if len(cart)==0:
    counter=0
  else:
    counter=1
  product=Product.objects.get(id=id)
  return render(request, 'app/productdetail.html',{"p":product,"counter":counter})
 else:
   product=Product.objects.get(id=id)
   return render(request, 'app/productdetail.html',{"p":product})

@login_required(login_url="/login/")
def add_to_cart(request,id):
 product=Product.objects.get(id=id)
 cart=Cart(user=request.user,product=product)
 cart.save()
 return redirect("/cart/")


@login_required(login_url="/login/")
def plus(request,id):
  prod_id=id
  cart=Cart.objects.get(user=request.user,product=prod_id)
  cart.quantity+=1
  cart.save()
  print(cart)
  return redirect("/cart/")
@login_required(login_url="/login/")
def remove(request,id):
  cart=Cart.objects.filter(user=request.user,product=id)
  cart.delete()
  return redirect("/cart/")
@login_required(login_url="/login/")
def minus(request,id):
  cart=Cart.objects.get(user=request.user,product=id)
  if cart.quantity==1:
    return redirect(f"/remove/{id}")
  else:
    cart.quantity-=1
    cart.save()
    return redirect("/cart/")

@login_required(login_url="/login/")
def profile(request):
 if request.method=="POST":
   form=ProfileForm(request.POST)
   if form.is_valid():
     user=request.user
     name=form.cleaned_data.get("name")
     location=form.cleaned_data.get("location")
     city=form.cleaned_data.get("city")
     zipcode=form.cleaned_data.get("zipcode")
     state=form.cleaned_data.get("state")
     customer=Customer(user=user,name=name,location=location,city=city,zipcode=zipcode,state=state)
     customer.save()
     messages.success(request,"Profile Data Added successfully!!")
     return redirect("/profile/")
   else:
     messages.error(request,"Please add data correctly!!")
 else:
   form=ProfileForm()
 return render(request, 'app/profile.html',{"active":"btn-primary","form":form})

@login_required(login_url="/login/")
def address(request):
 add=Customer.objects.filter(user=request.user)
 return render(request, 'app/address.html',{"active":"btn-primary","add":add})

@login_required(login_url="/login/")
def orders(request):
    orders = OrderPlaced.objects.filter(user=request.user)
    empty = 1 if len(orders) == 0 else 2
    return render(request, 'app/orders.html', {
        "orders": orders,
        "empty": empty
    })

def mobile(request,data=None):
 if  data:
    if data=="apple":
      mobiles = Product.objects.filter(category="M",brand="apple")
    elif data=="google":
      mobiles = Product.objects.filter(category="M",brand="google")
    elif data=="above":
      mobiles = Product.objects.filter(category="M",discounted_price__gt=50000)
    else:
      mobiles = Product.objects.filter(category="M",discounted_price__lte=50000)
 else:
    mobiles = Product.objects.filter(category="M")
 return render(request, 'app/mobile.html',{"mobiles":mobiles})

def laptop(request,data=None):
 if  data:
    if data=="dell":
      laptops = Product.objects.filter(category="L",brand="DELL")
    elif data=="acer":
      laptops = Product.objects.filter(category="L",brand="ACER")
    elif data=="hp":
      laptops = Product.objects.filter(category="L",brand="HP")
    elif data=="above":
      laptops = Product.objects.filter(category="L",discounted_price__gt=70000)
    else:
      laptops = Product.objects.filter(category="L",discounted_price__lte=70000) 
 else:
    laptops = Product.objects.filter(category="L")
 return render(request, 'app/laptop.html',{"laptop":laptops})

def topwear(request,data=None):
 if  data:
    if data=="hilfiger":
      topwears = Product.objects.filter(category="TW",brand="Hilfiger")
    elif data=="lee":
      topwears = Product.objects.filter(category="TW",brand="Lee")
    
    elif data=="above":
      topwears = Product.objects.filter(category="TW",discounted_price__gt=400)
    else:
      topwears = Product.objects.filter(category="TW",discounted_price__lte=400) 
 else:
    topwears = Product.objects.filter(category="TW")
 return render(request, 'app/topwear.html',{"topwear":topwears})

def bottomwear(request,data=None):
 if  data:
    if data=="hilfiger":
      bottomwears = Product.objects.filter(category="BW",brand="Hilfiger")
    elif data=="lee":
      bottomwears = Product.objects.filter(category="BW",brand="Lee")
    
    elif data=="above":
      bottomwears = Product.objects.filter(category="BW",discounted_price__gt=800)
    else:
      bottomwears = Product.objects.filter(category="BW",discounted_price__lte=800)
 else:
    bottomwears = Product.objects.filter(category="BW")
 return render(request, 'app/bottomwear.html',{"bottomwear":bottomwears})

def userlogin(request):
 if request.method=="POST":
   username=request.POST["username"]
   loginpassword=request.POST["loginpassword"]
   if not username or not loginpassword:
     return JsonResponse({"status":"error","message":"All the fields are required!!"})
   try:
     checkemail=User.objects.get(username=username)
     user=authenticate(request,username=username,password=loginpassword)
     if user is not None:
       login(request,user)
       return JsonResponse({"status":"success"})
     else:
       return JsonResponse({"status":"error","message":"Invalid Credentials!!"})
   except:
     return JsonResponse({"status":"error","message":"Please Register, username do not exist"})
 return render(request, 'app/login.html')

def customerregistration(request):
 if request.method=="POST":
   email=request.POST["email"]
   password=request.POST["password"]
   cpassword=request.POST["confirmpassword"]
   name=request.POST["name"]
   print(name,email,cpassword,password)
   if User.objects.filter(username=name).exists():
    return JsonResponse({"status": "error", "message": "Username already exists!! Please login now..."})
   elif password!=cpassword:
    return JsonResponse({"status":"error","message":"Passwords do not match"})
   elif len(password)<8:
    return JsonResponse({"status":"error","message":"Passwords should be atleast 8 characters"})
   else:
    user=User.objects.create_user(username=name,email=email,password=password)
    user.save()
    return JsonResponse({"status":"success","message":"User created successfully!!"}) 
 return render(request, 'app/customerregistration.html')

@login_required(login_url="/login/")
def cart(request):
    carts = Cart.objects.filter(user=request.user)
    customer = Customer.objects.filter(user=request.user)
    if len(carts) == 0:
        return render(request, "app/emptycart.html")
    amount = 0
    for cart in carts:
        amount += (cart.product.discounted_price * cart.quantity)
    total = int(amount + 70)
    if request.method == "POST":
        amount_paise = total * 100   
        order = client.order.create({
            "amount": amount_paise,
            "currency": "INR",
            "payment_capture": "1"
        })
        payment = Payment.objects.create(
            user=request.user,
            amount=total,
            razorpay_order_id=order['id'],
        )
        context = {
            "order_id": order['id'],
            "key": settings.RAZORPAY_ID,
            "amount": amount_paise,
            "customer": customer,
            "carts": carts,
            "total": total,
            "payment": payment,
            "amount_rupees":amount  
        }
        return render(request, 'app/checkout.html', context)
    else:
        return render(request, "app/cart.html", {
            "carts": carts,
            "amount": amount,
            "total": total
        })

@csrf_exempt
def verify_payment(request):
    if request.method == "POST":
        payment_id = request.POST.get('razorpay_payment_id')
        order_id = request.POST.get('razorpay_order_id')
        signature = request.POST.get('razorpay_signature')
        address_id = request.POST.get('address') 
        payment = Payment.objects.get(razorpay_order_id=order_id)
        params_dict = {
            'razorpay_order_id': order_id,
            'razorpay_payment_id': payment_id,
            'razorpay_signature': signature
        }

        try:
            client.utility.verify_payment_signature(params_dict)
            payment.razorpay_payment_id = payment_id
            payment.razorpay_signature = signature
            payment.paid = True
            payment.save()
            user = payment.user
            carts = Cart.objects.filter(user=user)
            customer = Customer.objects.get(id=address_id)
            for cart in carts:
                OrderPlaced.objects.create(
                    user=user,
                    customer=customer,
                    product=cart.product,
                    quantity=cart.quantity,
                    payment=payment 
                )
                cart.delete() 
            return redirect("/orders/")
        except Exception as e:
          print("ERROR:", e)
          return HttpResponseBadRequest("Payment Failed")

@login_required(login_url="/login/")
def userlogout(request):
  logout(request)
  return redirect("/login/")







