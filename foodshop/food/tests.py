from django.test import TestCase
from django.contrib.auth.models import User
from food.models import Category, Product, Cart, CartItem, Order, OrderItem

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('testuser', 'test@example.com', 'password')
        self.category = Category.objects.create(cat_name='Burgers')
        self.product = Product.objects.create(
            cat=self.category,
            name='Test Burger',
            price=150,
            quantity=10,
            description='A delicious test burger.',
            is_published=True
        )

    def test_product_creation(self):
        self.assertEqual(self.product.name, 'Test Burger')
        self.assertEqual(self.product.cat.cat_name, 'Burgers')

    def test_cart_item_total_price(self):
        cart = Cart.objects.create(user=self.user)
        cart_item = CartItem.objects.create(cart=cart, product=self.product, quantity=3)
        self.assertEqual(cart_item.total_price, 450)

    def test_order_creation(self):
        order = Order.objects.create(
            user=self.user,
            name='Test User',
            email='test@example.com',
            address='123 Test St',
            phone_number='1234567890',
            total_amount=150,
            payment_method='COD'
        )
        self.assertEqual(order.status, 'PENDING')
        
        order_item = OrderItem.objects.create(
            order=order,
            product=self.product,
            product_name=self.product.name,
            price=self.product.price,
            quantity=1
        )
        self.assertEqual(order_item.price, 150)
