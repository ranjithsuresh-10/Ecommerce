from http.client import responses

from django.shortcuts import render,redirect
from django.views import View
from shop.models import Product
from cart.models import Cart
from cart.forms import OrderForm
from django.contrib import messages
import razorpay
import uuid
# Create your views here.

class Addtocart(View):
    def get(self,request,i):
        p=Product.objects.get(id=i)
        u=request.user
        try:
            c=Cart.objects.get(user=u,product=p)
            c.quentity+=1
            c.save()
        except:
            c=Cart.objects.create(user=u,product=p,quentity=1)
            c.save()
        return redirect('cart:cartview')

class Minus(View):
    def get(self,request,i):
        p=Product.objects.get(id=i)
        u=request.user
        c=Cart.objects.get(user=u,product=p)
        try:
            if(c.quentity>1):
                c.quentity-=1
                c.save()
            else:
                c.delete()
        except:
            pass
        return redirect('cart:cartview')

class CartView(View):
    def get(self,request):
        u=request.user
        c=Cart.objects.filter(user=u)
        total=0
        for i in c:
            total+=i.product.price*i.quentity
        context={'cart':c,'total':total}
        return render(request,'cart.html',context)

class Delete(View):
    def get(self,request,i):
        p = Product.objects.get(id=i)
        u = request.user
        c = Cart.objects.filter(user=u, product=p)
        c.delete()
        return redirect('cart:cartview')

def checkstock(c):
    stock=True
    for i in c:
        if i.product.stock<i.quentity:
            stock=False
            break
    else:
        stock=True
    return stock

class CheckOut(View):
    def post(self,request):
        form_instance=OrderForm(request.POST)
        if form_instance.is_valid():
            o=form_instance.save(commit=False)
            u=request.user
            o.user=u
            c=Cart.objects.filter(user=u)
            total=0
            for i in c:
                total+=i.subtotal()
            o.amount=total
            o.save()
            if(o.payment_method=="online"):
                client=razorpay.Client(auth=('rzp_test_RckxvNKWdk5KAb','foCwdqkrFP75GOuDqOqvLig4'))
                print(client)
                #place order
                response_payment=client.order.create(dict(amount=total*100,currency='INR'))
                print(response_payment)
                id=response_payment['id']
                o.order_id=id
                o.save()
                context={'payment':response_payment}
            else:
                c = Cart.objects.filter(user=u)
                o.is_ordered = True
                uid = uuid.uuid4().hex[:14]
                id = 'order_COD' + uid
                o.order_id = id
                o.save()
                order = Order.objects.get(order_id=id)
                for i in c:
                    o = Order_items.objects.create(order=order, product=i.product, quentity=i.quentity)
                    o.save()
                    o.product.stock -= o.quentity
                    o.product.save()
                c.delete()
            return render(request,'payment.html')
    def get(self,request):
        u=request.user
        c=Cart.objects.filter(user=u)
        print(c)

        stock=checkstock(c)
        if stock:

            form_instance=OrderForm()
            context={'form':form_instance}
            return render(request,'checkout.html',context)
        else:

            messages.error(request,"cant place order")
            return render(request,'checkout.html')


from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.contrib.auth.models import User
from django.contrib.auth import login
from cart.models import Order,Order_items
@method_decorator(csrf_exempt,name="dispatch")
class Payment_success(View):
    def post(self,request,i):
        print(i)
        u=User.objects.get(username=i)
        login(request,u)
        response=request.POST
        print(response)
        id=response['razorpay_order_id']
        print(id)
        order=Order.objects.get(order_id=id)
        order.is_ordered=True
        order.save()

        c=Cart.objects.filter(user=u)
        for i in c:
            o=Order_items.objects.create(order=order,product=i.product,quentity=i.quentity)
            o.save()
            o.product.stock-=o.quentity
            o.product.save()
        c.delete()
        return render(request,'payment_success.html')

class YourOrders(View):
    def get(self,request):
        u=request.user
        o=Order.objects.filter(user=u,is_ordered=True)
        context={'order':o}
        return render(request,'yourorders.html',context)