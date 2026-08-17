from decimal import Decimal
from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.contrib import messages
from django.views.decorators.http import require_POST
from .models import Product, Order, OrderItem
from .cart import Cart

def home(request):
    """
    Homepage view with hero banner, category filters, search input, sorting, and product grid.
    """
    products = Product.objects.all()
    categories = Product.objects.values_list('category', flat=True).distinct().order_by('category')
    
    search_query = request.GET.get('q', '').strip()
    selected_category = request.GET.get('category', '').strip()
    selected_sort = request.GET.get('sort', '').strip()

    if search_query:
        products = products.filter(name__icontains=search_query) | products.filter(description__icontains=search_query)

    if selected_category:
        products = products.filter(category=selected_category)

    if selected_sort == 'price_asc':
        products = products.order_by('price')
    elif selected_sort == 'price_desc':
        products = products.order_by('-price')
    elif selected_sort == 'rating':
        products = products.order_by('-rating')
    elif selected_sort == 'newest':
        products = products.order_by('-created_at')
    elif selected_sort == 'name':
        products = products.order_by('name')

    featured_products = Product.objects.filter(is_featured=True)[:4]

    context = {
        'products': products,
        'featured_products': featured_products,
        'categories': categories,
        'selected_category': selected_category,
        'search_query': search_query,
        'selected_sort': selected_sort,
        'total_products': products.count(),
    }
    return render(request, 'store/home.html', context)


def product_detail(request, pk):
    """
    Detailed product page view with image gallery, availability, quantity selector, and related products.
    """
    product = get_object_or_404(Product, pk=pk)
    related_products = Product.objects.filter(category=product.category).exclude(pk=pk)[:4]

    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'store/product_detail.html', context)


def cart_detail(request):
    """
    Shopping cart view displaying items, quantity controls, subtotals, and totals.
    """
    cart = Cart(request)
    subtotal = cart.get_total_price()
    shipping_cost = Decimal('0.00') if subtotal >= Decimal('50.00') or subtotal == 0 else Decimal('5.00')
    grand_total = subtotal + shipping_cost

    context = {
        'cart': cart,
        'subtotal': subtotal,
        'shipping_cost': shipping_cost,
        'grand_total': grand_total,
    }
    return render(request, 'store/cart.html', context)


@require_POST
def cart_add(request, product_id):
    """
    Add product to cart via POST or AJAX.
    """
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    
    try:
        quantity = int(request.POST.get('quantity', 1))
        if quantity < 1:
            quantity = 1
    except ValueError:
        quantity = 1

    cart.add(product=product, quantity=quantity)

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({
            'status': 'success',
            'message': f'"{product.name}" added to cart!',
            'cart_count': len(cart),
            'cart_total': float(cart.get_total_price()),
        })

    messages.success(request, f'"{product.name}" added to cart.')
    next_url = request.POST.get('next', 'store:cart_detail')
    return redirect(next_url)


@require_POST
def cart_update(request, product_id):
    """
    Update item quantity in cart.
    """
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    
    try:
        quantity = int(request.POST.get('quantity', 1))
    except ValueError:
        quantity = 1

    if quantity <= 0:
        cart.remove(product)
    else:
        cart.add(product=product, quantity=quantity, override_quantity=True)

    subtotal = cart.get_total_price()
    shipping_cost = Decimal('0.00') if subtotal >= Decimal('50.00') or subtotal == 0 else Decimal('5.00')
    grand_total = subtotal + shipping_cost

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        # Find item total for this product
        item_total = Decimal('0.00')
        for item in cart:
            if item['product'].id == product.id:
                item_total = item['total_price']
                break

        return JsonResponse({
            'status': 'success',
            'cart_count': len(cart),
            'item_total': f'{item_total:.2f}',
            'subtotal': f'{subtotal:.2f}',
            'shipping_cost': f'{shipping_cost:.2f}',
            'grand_total': f'{grand_total:.2f}',
        })

    return redirect('store:cart_detail')


@require_POST
def cart_remove(request, product_id):
    """
    Remove item from cart.
    """
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        subtotal = cart.get_total_price()
        shipping_cost = Decimal('0.00') if subtotal >= Decimal('50.00') or subtotal == 0 else Decimal('5.00')
        grand_total = subtotal + shipping_cost
        return JsonResponse({
            'status': 'success',
            'message': f'"{product.name}" removed from cart.',
            'cart_count': len(cart),
            'subtotal': f'{subtotal:.2f}',
            'shipping_cost': f'{shipping_cost:.2f}',
            'grand_total': f'{grand_total:.2f}',
        })

    messages.info(request, f'"{product.name}" removed from cart.')
    return redirect('store:cart_detail')


def checkout(request):
    """
    Checkout page view and order placement handler.
    """
    cart = Cart(request)
    if len(cart) == 0:
        messages.warning(request, "Your cart is empty. Add some products before checking out!")
        return redirect('store:home')

    subtotal = cart.get_total_price()
    shipping_cost = Decimal('0.00') if subtotal >= Decimal('50.00') else Decimal('5.00')
    grand_total = subtotal + shipping_cost

    errors = {}
    form_data = {}

    if request.method == 'POST':
        form_data = {
            'customer_name': request.POST.get('customer_name', '').strip(),
            'email': request.POST.get('email', '').strip(),
            'phone': request.POST.get('phone', '').strip(),
            'address': request.POST.get('address', '').strip(),
            'city': request.POST.get('city', '').strip(),
            'state': request.POST.get('state', '').strip(),
            'pincode': request.POST.get('pincode', '').strip(),
        }

        # Form Validations
        if not form_data['customer_name']:
            errors['customer_name'] = "Full name is required."
        if not form_data['email']:
            errors['email'] = "Email address is required."
        if not form_data['phone']:
            errors['phone'] = "Phone number is required."
        if not form_data['address']:
            errors['address'] = "Delivery address is required."
        if not form_data['city']:
            errors['city'] = "City is required."
        if not form_data['state']:
            errors['state'] = "State is required."
        if not form_data['pincode']:
            errors['pincode'] = "Pincode is required."

        if not errors:
            order = Order.objects.create(
                customer_name=form_data['customer_name'],
                email=form_data['email'],
                phone=form_data['phone'],
                address=form_data['address'],
                city=form_data['city'],
                state=form_data['state'],
                pincode=form_data['pincode'],
                total_amount=grand_total,
                status='Pending'
            )

            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    quantity=item['quantity'],
                    price=item['price']
                )

            # Clear cart
            cart.clear()

            messages.success(request, f"Order placed successfully! Order ID: {order.order_number}")
            return redirect('store:order_success', order_id=order.id)

    context = {
        'cart': cart,
        'subtotal': subtotal,
        'shipping_cost': shipping_cost,
        'grand_total': grand_total,
        'errors': errors,
        'form_data': form_data,
    }
    return render(request, 'store/checkout.html', context)


def order_success(request, order_id):
    """
    Order confirmation view displaying placed order details.
    """
    order = get_object_or_404(Order, id=order_id)
    context = {
        'order': order,
    }
    return render(request, 'store/success.html', context)
