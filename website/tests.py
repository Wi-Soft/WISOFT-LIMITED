from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
import hashlib

from .models import Company, ContactMessage


class RegistrationTests(TestCase):
    def test_signup_accepts_rendered_fields(self):
        response = self.client.post(reverse('register'), {
            'full_name': 'Test User',
            'email': 'test@example.com',
            'phone_number': '555-0100',
            'password': 'V3ryStrongPassword!',
            'agree_terms': 'on',
        })

        self.assertRedirects(response, reverse('verify_signup'))
        user = User.objects.get(email='test@example.com')
        self.assertEqual(user.username, 'test@example.com')
        self.assertEqual(user.first_name, 'Test User')
        self.assertTrue(user.check_password('V3ryStrongPassword!'))
        self.assertFalse(user.is_active)

        session = self.client.session
        session['signup_code_hash'] = hashlib.sha256(b'123456').hexdigest()
        session['signup_code_expires'] = timezone.now().timestamp() + 600
        session['signup_user_id'] = user.id
        session.save()

        response = self.client.post(reverse('verify_signup'), {'code': '123456'})
        self.assertRedirects(response, reverse('dashboard'))
        user.refresh_from_db()
        self.assertTrue(user.is_active)


class MarketPageTests(TestCase):
    def test_company_can_be_submitted_for_marketplace_approval(self):
        response = self.client.post(reverse('market'), {
            'name': 'Apex Supplies',
            'description': 'Construction and hardware supplier.',
            'about': 'A local supplier serving builders and contractors.',
            'location': 'Nairobi, Kenya',
            'products_dealt': 'Tiles, cement, plumbing supplies',
        })

        self.assertRedirects(response, reverse('market'))
        company = Company.objects.get(name='Apex Supplies')
        self.assertFalse(company.is_active)
        self.assertEqual(company.location, 'Nairobi, Kenya')
        self.assertEqual(company.products_dealt, 'Tiles, cement, plumbing supplies')

    def test_approved_company_details_are_displayed_on_market_page(self):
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

        response = self.client.get(reverse('market'))

        self.assertContains(response, company.name)
        self.assertContains(response, company.description)
        self.assertContains(response, company.location)
        self.assertContains(response, company.products_dealt)
        self.assertNotContains(response, 'Pending Supplies')


class ProjectPageTests(TestCase):
    def test_project_page_lists_market_submissions(self):
        approved = Company.objects.create(
            name='Apex Supplies',
            slug='apex-project',
            description='Construction supplier.',
            about='Trusted local supplier.',
            location='Nairobi',
            products_dealt='Cement and tiles',
            is_active=True,
        )
        pending = Company.objects.create(
            name='Pending Works',
            slug='pending-project',
            description='Pending marketplace submission.',
            is_active=False,
        )

        response = self.client.get(reverse('project'))

        self.assertContains(response, approved.name)
        self.assertContains(response, approved.description)
        self.assertContains(response, 'Approved')
        self.assertContains(response, pending.name)
        self.assertContains(response, 'Pending review')


class ContactPageTests(TestCase):
    def test_contact_page_renders(self):
        response = self.client.get(reverse('contact'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'contact.html')

    def test_contact_message_can_be_submitted(self):
        response = self.client.post(reverse('contact'), {
            'first_name': 'Test',
            'last_name': 'User',
            'email': 'test@example.com',
            'message': 'Please contact me.',
        })

        self.assertRedirects(response, reverse('contact'))
        self.assertTrue(ContactMessage.objects.filter(email='test@example.com').exists())

