from django.shortcuts import render,redirect
from django.views import View
from shop.models import Category
from shop.models import Product
from shop.forms import SignupForm, LoginForm, CategoriesForm, ProductForm, StockForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages


# Create your views here.
class Categories(View):
    def get(self,request):
        c=Category.objects.all()
        context={'categories':c}
        return render(request,'Categories.html',context)

class ProductView(View):
    def get(self,request,i):
        c = Category.objects.get(id=i)
        context = {'categories': c}
        return render(request, 'product.html',context)

class ProductDetailView(View):
    def get(self,request,i):
        p=Product.objects.get(id=i)
        context={'product':p}
        return render(request,'detail.html',context)

class Register(View):
    def get(self,request):
        form_instance=SignupForm()
        context={'form':form_instance}
        return render(request,'register.html',context)

    def post(self,request):
        form_instance=SignupForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('shop:login')
        else:
            print(form_instance.errors)
            return render(request,'register.html',{'form':form_instance})

class Login(View):
    def post(self,request):
        form_instance=LoginForm(request.POST)
        if form_instance.is_valid():
            u=form_instance.cleaned_data['username']
            p=form_instance.cleaned_data['password']
            user=authenticate(username=u,password=p)

            if user and user.is_superuser==True:
                login(request,user)
                return redirect('shop:Categories')
            elif user and user.is_superuser!=True:
                login(request,user)
                return redirect('shop:Categories')
            else:
                messages.error(request,'invalid user credentials')
        return render(request,'login.html')
    def get(self,request):
        form_instance = LoginForm()
        context = {'form': form_instance}
        return render(request, 'login.html', context)
class Logout(View):
    def get(self,request):
        logout(request)
        return redirect('shop:login')

class AddCategory(View):
    def get(self,request):
        form_instance=CategoriesForm()
        context= {'form': form_instance}
        return render(request,'addcategories.html',context)
    def post(self,request):
        form_instance=CategoriesForm(request.POST,request.FILES)
        if(form_instance.is_valid):
            form_instance.save()
            return render(request,'addcategories.html')

class AddProduct(View):
    def get(self,request):
        form_instance=ProductForm()
        context= {'form': form_instance}
        return render(request,'addproduct.html',context)
    def post(self,request):
        form_instance=ProductForm(request.POST,request.FILES)
        if(form_instance.is_valid):
            form_instance.save()
            return render(request,'addproduct.html')

class Addstock(View):
    def get(self,request,i):
        p=Product.objects.get(id=i)
        form_instance = StockForm(instance=p)
        context= {'form': form_instance}
        return render(request,'addstock.html',context)
    def post(self,request,i):
        p = Product.objects.get(id=i)
        form_instance=StockForm(request.POST,instance=p)
        if(form_instance.is_valid):
            form_instance.save()
            return render(request,'addstock.html')
        else:
            print("error")
            return render(request,'addstock.html')

