from django.shortcuts import render, redirect

from .models import Product, Cart


def add_product(request):

    if request.method == 'POST':

        Product.objects.create(

            p_name=request.POST.get('p_name'),
            p_type=request.POST.get('p_type'),
            p_price=request.POST.get('p_price'),
            p_quantity=request.POST.get('p_quantity')

        )

        return redirect('/view_products/')

    return render(request, 'product_form.html')


def view_products(request):

    products = Product.objects.all()

    return render(request,
                  'view_products.html',
                  {'products': products})


def add_to_cart(request, id):

    product = Product.objects.get(p_id=id)

    Cart.objects.create(

        product=product,

        cart_quantity=1,

        total_price=product.p_price

    )

    return render(request,
                  'cart_success.html',
                  {'product': product})


def view_cart(request):

    cart_items = Cart.objects.all()

    return render(request,
                  'view_cart.html',
                  {'cart_items': cart_items})


def update_cart(request, id):

    cart_item = Cart.objects.get(cart_id=id)

    if request.method == 'POST':

        quantity = int(request.POST.get('cart_quantity'))

        cart_item.cart_quantity = quantity

        cart_item.total_price = (
                quantity * cart_item.product.p_price
        )

        cart_item.save()

        return redirect('/view_cart/')

    return render(request,
                  'update_cart.html',
                  {'cart_item': cart_item})


def delete_cart(request, id):

    cart_item = Cart.objects.get(cart_id=id)

    cart_item.delete()

    return redirect('/view_cart/')


def delete_product(request, id):

    product = Product.objects.get(p_id=id)

    product.delete()

    return redirect('/view_products/')


def update_product(request, id):

    product = Product.objects.get(p_id=id)

    if request.method == 'POST':

        product.p_name = request.POST.get('p_name')
        product.p_type = request.POST.get('p_type')
        product.p_price = request.POST.get('p_price')
        product.p_quantity = request.POST.get('p_quantity')

        product.save()

        return redirect('/view_products/')

    return render(request,
                  'update_product.html',
                  {'product': product})