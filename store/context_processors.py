from .cart import Cart

def cart_context(request):
    """
    Context processor making cart instance and cart item count available across all templates.
    """
    cart = Cart(request)
    return {
        'cart': cart,
        'cart_count': len(cart),
        'cart_total': cart.get_total_price(),
    }
