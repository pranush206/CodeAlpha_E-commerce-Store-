from django.test import TestCase, Client
from django.urls import reverse
from .models import Product, Order, OrderItem

class ShopEaseECommerceTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.product = Product.objects.create(
            name="Test Headphones",
            description="High quality test headphones",
            price=99.99,
            old_price=129.99,
            image="/static/images/products/headphones.svg",
            category="Audio",
            stock=10,
            rating=4.8,
            reviews_count=10,
            is_featured=True
        )

    def test_homepage_status_and_content(self):
        response = self.client.get(reverse('store:home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Headphones")
        self.assertContains(response, "ShopEase")

    def test_product_detail_view(self):
        response = self.client.get(reverse('store:product_detail', args=[self.product.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Headphones")
        self.assertContains(response, "High quality test headphones")

    def test_cart_add_and_session(self):
        response = self.client.post(
            reverse('store:cart_add', args=[self.product.id]),
            {'quantity': 2}
        )
        self.assertEqual(response.status_code, 302)
        cart = self.client.session.get('cart')
        self.assertIn(str(self.product.id), cart)
        self.assertEqual(cart[str(self.product.id)]['quantity'], 2)

    def test_checkout_creates_order_and_clears_cart(self):
        # First add product to cart
        self.client.post(reverse('store:cart_add', args=[self.product.id]), {'quantity': 2})
        
        # Post checkout form
        checkout_data = {
            'customer_name': 'John Doe',
            'email': 'john@example.com',
            'phone': '1234567890',
            'address': '123 Main Street',
            'city': 'New York',
            'state': 'NY',
            'pincode': '10001',
        }
        response = self.client.post(reverse('store:checkout'), checkout_data)
        
        # Should redirect to order_success page
        self.assertEqual(response.status_code, 302)
        order = Order.objects.get(customer_name='John Doe')
        self.assertEqual(order.email, 'john@example.com')
        self.assertEqual(order.items.count(), 1)
        self.assertEqual(order.items.first().product, self.product)
        self.assertEqual(order.items.first().quantity, 2)
        
        # Verify cart was cleared (key deleted from session)
        cart = self.client.session.get('cart')
        self.assertIsNone(cart)
