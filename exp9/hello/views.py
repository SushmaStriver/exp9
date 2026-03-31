from django.shortcuts import render, redirect
from .models import Product
from django.core.mail import send_mail
from django.conf import settings


# READ
def home(request):
    products = Product.objects.all()
    return render(request, 'hello/home.html', {'products': products})


# CREATE
def add_product(request):
    if request.method == "POST":
        name = request.POST.get("name")
        price = request.POST.get("price")

        Product.objects.create(name=name, price=price)
        return redirect('home')

    return render(request, "hello/add_product.html")


# UPDATE
def update_product(request, id):
    product = Product.objects.get(id=id)

    if request.method == "POST":
        product.name = request.POST.get("name")
        product.price = request.POST.get("price")
        product.save()
        return redirect('home')

    return render(request, "hello/update_product.html", {"product": product})


# DELETE
def delete_product(request, id):
    product = Product.objects.get(id=id)
    product.delete()
    return redirect('home')


# EMAIL
def send_email(request):
    if request.method == "POST":
        to = request.POST.get("to")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER,
            [to],
            fail_silently=False
        )

        return render(request, "hello/send_email.html", {"msg": "Email Sent Successfully"})

    return render(request, "hello/send_email.html")