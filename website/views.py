from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.views.decorators.cache import never_cache
from django.utils.text import slugify
from django.shortcuts import redirect, render, get_object_or_404
from .forms import RegistrationForm
from django.db import transaction
from django.db.models import Q, Min
from decimal import Decimal


@login_required(login_url='signin')
def home(request):
    from django.contrib import messages
    from django.db.models import Avg, Count
    from .models import Company, PortfolioRating

    if request.method == 'POST' and request.user.is_authenticated:
        try:
            rating = int(request.POST.get('rating', 0))
        except (TypeError, ValueError):
            rating = 0

        if 1 <= rating <= 5:
            PortfolioRating.objects.update_or_create(
                user=request.user,
                defaults={
                    'rating': rating,
                    'comment': request.POST.get('comment', '').strip(),
                },
            )
            messages.success(request, 'Thank you for rating WISOFT LIMITED.')
            return redirect('home')

        messages.error(request, 'Please select a rating between 1 and 5.')

    rating_stats = PortfolioRating.objects.aggregate(average=Avg('rating'), total=Count('id'))
    rating_average = rating_stats['average'] or 0
    rating_count = rating_stats['total']
    user_rating = None
    if request.user.is_authenticated:
        user_rating = PortfolioRating.objects.filter(user=request.user).first()

    tiles = [
        {
            'icon': '00',
            'value': 'Staff',
            'title': 'Professional Team',
            'description': 'Our team is composed of highly skilled professionals dedicated to delivering top-notch services.',
            'color': '#f59e0b',
        },
        {
            'icon': '01',
            'value': 'Fast',
            'title': 'Modern Tiles',
            'description': 'We have modern tiles for your house.',
            'color': '#2563eb',
        },
        {
            'icon': '02',
            'value': 'Secure',
            'title': 'Reliable Tiles',
            'description': 'Stable and secure applications built for long-term business growth.',
            'color': '#7c3aed',
        },
        {
            'icon': '03',
            'value': 'Smart',
            'title': 'Digital Solutions',
            'description': 'Creative tools that automate work and improve customer experiences.',
            'color': '#059669',
        },
        {
            'icon': '04',
            'value': '24/7',
            'title': 'Dedicated Support',
            'description': 'Friendly technical support when you need help or need a new feature.',
            'color': '#ea580c',
        },
        {
            'icon': '05',
            'value': 'Affordable',
            'title': 'Cost-Effective Solutions',
            'description': 'We provide cost-effective solutions for your business needs.',
            'color': '#d97706',
        },
        {
            'icon': '06',
            'value': 'Customizable',
            'title': 'Tailored Solutions',
            'description': 'We offer customizable solutions to meet your specific requirements.',
            'color': '#db2777',
        },
        {
            'icon': '07',
            'value': 'Innovative',
            'title': 'Cutting-Edge Technology',
            'description': 'We leverage the latest technology to deliver innovative solutions.',
            'color': '#f43f5e',
        },
        {
            'icon': '08',
            'value': 'Collaborative',
            'title': 'Team-Oriented Approach',
            'description': 'We work closely with our clients to ensure their success.',
            'color': '#8b5cf6',
        }
    ]
    companies = Company.objects.filter(is_active=True).prefetch_related('products').order_by('name')[:6]

    return render(request, 'home.html', {
        'tiles': tiles,
        'rating_average': rating_average,
        'rating_count': rating_count,
        'user_rating': user_rating,
        'market_companies': companies,
    })

def fooder(request):
    return render(request, 'fooder.html')

def about(request):
    return render(request, 'About.html')


def services_context():
    services = [
        {'icon': '🌐', 'name': 'Web Development', 'description': 'Responsive websites and web applications', 'value': '8+', 'change': 'Modern solutions'},
        {'icon': '⚙️', 'name': 'Digital Systems', 'description': 'Custom business digital solutions', 'value': '12+', 'change': 'Growing delivery'},
        {'icon': '🎨', 'name': 'Brand & Marketing', 'description': 'Brand and marketing support', 'value': '6+', 'change': 'Client focused'},
        {'icon': '🛡️', 'name': 'Support', 'description': 'Reliable ongoing technical support', 'value': '24/7', 'change': 'Support ready'},
    ]
    highlights = [
        {'icon': '🌐', 'title': 'Website solution delivered', 'time': '2m ago'},
        {'icon': '⚙️', 'title': 'Custom system launched', 'time': '6m ago'},
        {'icon': '🎨', 'title': 'Brand update completed', 'time': '13m ago'},
        {'icon': '🛡️', 'title': 'Support request resolved', 'time': '17m ago'},
    ]
    return {
        'services_intro': 'Explore WISOFT website, business systems, branding and support services.',
        'services': services,
        'highlights': highlights,
        'delivery_score': 98,
        'delivery_status': 'On Track',
        'active_services': len(services),
        'active_projects': '12',
        'response_time': '22ms',
        'availability': '99.9%',
        'trend_labels': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
        'trend_values': [50, 70, 45, 90, 65, 80, 55],
        'capacity_labels': ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12'],
        'capacity_values': [4, 7, 5, 9, 6, 10, 7, 11, 8, 9, 6, 10],
    }


def services(request):
    return render(request, 'Services.html', services_context())

from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def dashboard_view(request):
    return redirect('dashboard')

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            if User.objects.filter(email=email).exists():
                form.add_error('email', 'An account with that email address already exists.')
            else:
                user = User.objects.create_user(
                    username=email,
                    email=email,
                    password=form.cleaned_data['password'],
                    first_name=form.cleaned_data['full_name'],
                )
                login(request, user)
                return redirect('dashboard')
    else:
        form = RegistrationForm()
    return render(request, 'signup.html', {'form': form})

def signin(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect(request.GET.get('next', 'dashboard'))
    else:
        form = AuthenticationForm(request)
    return render(request, 'signin.html', {'form': form})


def signout(request):
    logout(request)
    return redirect('home')


@login_required(login_url='signin')
@never_cache
def dashboard(request):
    return render(request, 'Services.html', services_context())

@login_required(login_url='signin')
def order(request):
    from django.urls import reverse
    from django.contrib import messages
    from .models import Company, Product, StockMovement

    selected_product = None

    product_id = request.GET.get('product') or request.GET.get('tile') or request.POST.get('product')
    ordered_quantity = request.GET.get('quantity')

    try:
        ordered_quantity = int(ordered_quantity) if ordered_quantity else 1
    except (TypeError, ValueError):
        ordered_quantity = 1

    if product_id:
        selected_product = get_object_or_404(Product, id=product_id)
        request.session['selected_product_id'] = selected_product.id
    else:
        selected_product_id = request.session.get('selected_product_id')
        if selected_product_id:
            selected_product = Product.objects.filter(id=selected_product_id).first()
        if not selected_product:
            selected_product = Product.objects.order_by('-created_at').first()

    if request.method == 'POST':
        product = get_object_or_404(Product, id=request.POST.get('product'))
        try:
            quantity = int(request.POST.get('quantity', 1))
        except (TypeError, ValueError):
            quantity = 0

        if quantity < 1:
            messages.error(request, 'Please enter a valid quantity.')
        elif quantity > product.stock:
            messages.error(request, f'Only {product.stock} units are available.')
        else:
            product.stock -= quantity
            product.save(update_fields=['stock'])
            StockMovement.objects.create(
                product=product,
                movement_type='OUT',
                quantity=quantity,
                note=f'Order placed by {request.user.username}',
            )
            messages.success(request, 'Your tile order was placed successfully.')
            return redirect(f"{reverse('order')}?product={product.id}&ordered=1")

        selected_product = product

    orders = StockMovement.objects.select_related('product').filter(
        movement_type='OUT'
    ).order_by('-created_at')

    companies = Company.objects.filter(is_active=True).order_by('name')
    search = request.GET.get('q', '').strip()
    if search:
        companies = companies.filter(
            Q(name__icontains=search)
            | Q(description__icontains=search)
            | Q(location__icontains=search)
            | Q(products_dealt__icontains=search)
        )

    return render(request, 'Order.html', {
        'selected_product': selected_product,
        'ordered_quantity': ordered_quantity,
        'selected_total': selected_product.price * ordered_quantity if selected_product else 0,
        'orders': orders,
        'companies': companies,
        'search': search,
    })


@login_required(login_url='signin')
def orders(request):
    from .models import Company, StockMovement

    orders = StockMovement.objects.select_related('product').all().order_by('-created_at')
    companies = Company.objects.filter(is_active=True).order_by('name')
    return render(request, 'Order.html', {'orders': orders, 'companies': companies})

@never_cache
def market(request):
    from django.contrib import messages
    from .models import Company

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        description = request.POST.get('description', '').strip()
        about = request.POST.get('about', '').strip()
        location = request.POST.get('location', '').strip()
        products_dealt = request.POST.get('products_dealt', '').strip()

        if not all([name, description, about, location, products_dealt]):
            messages.error(request, 'Please complete all required company details.')
        else:
            base_slug = slugify(name) or 'company'
            slug = base_slug
            suffix = 2
            while Company.objects.filter(slug=slug).exists():
                slug = f'{base_slug}-{suffix}'
                suffix += 1

            Company.objects.create(
                name=name,
                slug=slug,
                description=description,
                about=about,
                location=location,
                products_dealt=products_dealt,
                logo=request.FILES.get('logo'),
                is_active=False,
            )
            messages.success(request, 'Company submitted successfully. It will appear after approval.')
            return redirect('market')

    search = request.GET.get('q', '').strip()
    companies = Company.objects.filter(is_active=True).order_by('name')
    if search:
        companies = companies.filter(
            Q(name__icontains=search)
            | Q(description__icontains=search)
            | Q(location__icontains=search)
            | Q(products_dealt__icontains=search)
        )
    return render(request, 'market.html', {
        'search': search,
        'companies': companies,
    })


def hm_design(request):
    from .models import Company

    company = get_object_or_404(Company, slug='hm-design', is_active=True)
    return render(request, 'HmDesign.html', {'company': company})







def contact(request):
    return render(request, 'shop/contact.html')

def footer(request):
    return render(request, 'footer.html')