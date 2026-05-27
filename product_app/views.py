

# Create your views here.
from django.shortcuts import render, redirect
from .models import ProductModel, CartModel


def add_product(request):

    if request.method == "POST":

        p_name = request.POST.get('p_name')
        p_type = request.POST.get('p_type')
        p_price = request.POST.get('p_price')
        p_quantity = request.POST.get('p_quantity')

        ProductModel.objects.create(
            p_name=p_name,
            p_type=p_type,
            p_price=p_price,
            p_quantity=p_quantity,
        )

        return render(
            request,
            "success.html",
            {"message": "Product Added Successfully"}
        )

    return render(request, "product_form.html")


def view_all_products(request):

    products = ProductModel.objects.all()

    return render(request, "product_list.html", {
        "products": products
    })


def delete_product(request, id):

    product = ProductModel.objects.get(id=id)
    product.delete()

    return redirect('/view/')


def update_product(request, id):

    product = ProductModel.objects.get(id=id)

    if request.method == "POST":

        product.p_name = request.POST.get('p_name')
        product.p_type = request.POST.get('p_type')
        product.p_price = request.POST.get('p_price')
        product.p_quantity = request.POST.get('p_quantity')

        product.save()

        return redirect('/view/')

    return render(request, "update_product.html", {
        "product": product
    })

def add_to_cart(request, id):

    product = ProductModel.objects.get(id=id)

    CartModel.objects.create(
        product=product,
        quantity=1
    )

    return redirect('/cart/')

def view_cart(request):

    cart_items = CartModel.objects.all()

    return render(request, "cart.html", {
        "cart_items": cart_items
    })