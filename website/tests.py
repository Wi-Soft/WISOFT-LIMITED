from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Category, Company, Product


class RegistrationTests(TestCase):
    def test_signup_accepts_rendered_fields(self):
        response = self.client.post(reverse('register'), {
            'full_name': 'Test User',
            'email': 'test@example.com',
            'phone_number': '555-0100',
            'password': 'V3ryStrongPassword!',
            'agree_terms': 'on',
        })

        self.assertRedirects(response, reverse('dashboard'))
        user = User.objects.get(email='test@example.com')
        self.assertEqual(user.username, 'test@example.com')
        self.assertEqual(user.first_name, 'Test User')
        self.assertTrue(user.check_password('V3ryStrongPassword!'))


class BuyPageTests(TestCase):
    def test_company_can_be_submitted_for_marketplace_approval(self):
        response = self.client.post(reverse('buy'), {
            'name': 'Apex Supplies',
            'description': 'Construction and hardware supplier.',
            'about': 'A local supplier serving builders and contractors.',
            'location': 'Nairobi, Kenya',
            'products_dealt': 'Tiles, cement, plumbing supplies',
        })

        self.assertRedirects(response, reverse('buy'))
        company = Company.objects.get(name='Apex Supplies')
        self.assertFalse(company.is_active)
        self.assertEqual(company.location, 'Nairobi, Kenya')
        self.assertEqual(company.products_dealt, 'Tiles, cement, plumbing supplies')

    def test_approved_company_details_are_displayed_on_buy_page(self):
        company = Company.objects.create(
            name='Apex Supplies',
            slug='apex-supplies',
            description='Construction and hardware supplier.',
            about='A trusted local supplier for builders.',
            location='Nairobi, Kenya',
            products_dealt='Tiles and cement',
            is_active=True,
        )
        Company.objects.create(
            name='Pending Supplies',
            slug='pending-supplies',
            description='Not approved yet.',
            is_active=False,
        )

        response = self.client.get(reverse('buy'))

        self.assertContains(response, company.name)
        self.assertContains(response, company.description)
        self.assertContains(response, company.location)
        self.assertContains(response, company.products_dealt)
        self.assertNotContains(response, 'Pending Supplies')


class SelectedTileOrderTests(TestCase):
    def test_selected_tile_details_display_on_order_page(self):
        user = User.objects.create_user(username='tilecustomer', password='StrongPassword123!')
        category = Category.objects.create(name='Ceramic')
        Company.objects.create(
            name='Apex Supplies',
            slug='apex-supplies',
            description='Construction supplier.',
            about='Serving builders.',
            location='Nairobi',
            products_dealt='Tiles and cement',
            is_active=True,
        )
        Company.objects.create(
            name='Pending Supplies',
            slug='pending-supplies',
            description='Not approved yet.',
            is_active=False,
        )
        product = Product.objects.create(
            name='Selected Marble Tile',
            sku='SELECTED-001',
            category=category,
            description='A selected marble tile.',
            price='3200.00',
            stock=10,
        )
        self.client.login(username='tilecustomer', password='StrongPassword123!')

        response = self.client.get(reverse('order'), {'product': product.id})

        self.assertContains(response, 'Selected Tile')
        self.assertContains(response, 'Tile ID')
        self.assertContains(response, str(product.id))
        self.assertContains(response, product.name)
        self.assertContains(response, '3200.00')
        self.assertContains(response, 'Marketed Companies')
        self.assertContains(response, 'Apex Supplies')
        self.assertNotContains(response, 'Pending Supplies')
