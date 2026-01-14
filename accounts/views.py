from django.shortcuts import render
from .models import Product
from django.core.paginator import Paginator
from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Product, Cart

def view_products(request):
    products_list = Product.objects.all().order_by('id')  # All products
    paginator = Paginator(products_list, 5)  # 5 products per page

    page_number = request.GET.get('page')  # Get current page number
    page_obj = paginator.get_page(page_number)  # Get page object

    context = {'page_obj': page_obj}
    return render(request, 'viewproduct.html', context)


@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        cart_item.quantity += 1
    cart_item.save()

    return redirect('view_products')

@login_required
def view_cart(request):
    cart_items = Cart.objects.filter(user=request.user)
    return render(request, 'view_cart.html', {'cart_items': cart_items})

from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from .models import Product, Cart

@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        cart_item.quantity += 1
    cart_item.save()

    return redirect('view_cart')


@login_required
def view_cart(request):
    cart_items = Cart.objects.filter(user=request.user)
    return render(request, 'cart.html', {'cart_items': cart_items})


@login_required
def checkout(request):
    cart_items = Cart.objects.filter(user=request.user)

    total_price = sum(
        item.product.price * item.quantity for item in cart_items
    )

    if request.method == 'POST':
        # Order placed → clear cart
        cart_items.delete()
        return render(request, 'order_success.html')

    return render(request, 'checkout.html', {
        'cart_items': cart_items,
        'total_price': total_price
    })