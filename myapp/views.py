from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import Http404, HttpResponse
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme

PRODUCTS = [
    {
        "slug": "amber-vanilla-candle",
        "name": "Amber Vanilla Candle",
        "price": 24,
        "description": "Warm vanilla bean, amber resin, and a soft hint of sandalwood.",
        "details": "Hand-poured soy wax with a clean burn and a 40-hour glow.",
        "notes": ["Soy wax", "Cotton wick", "40-hour burn"],
        "image": "images/amber-vanilla-candle.png",
    },
    {
        "slug": "lavender-moon-candle",
        "name": "Lavender Moon Candle",
        "price": 22,
        "description": "Relaxing lavender, chamomile, and a touch of fresh linen.",
        "details": "Designed for calm evenings, baths, and slow Sunday resets.",
        "notes": ["Relaxing aroma", "Natural oils", "Gift-ready jar"],
        "image": "images/lavender-moon-candle.svg",
    },
    {
        "slug": "citrus-clove-candle",
        "name": "Citrus Clove Candle",
        "price": 26,
        "description": "Bright citrus peel balanced with clove and cedarwood spice.",
        "details": "A lively seasonal blend that feels fresh without losing warmth.",
        "notes": ["Seasonal favorite", "Phthalate-free fragrance", "Eco-friendly packaging"],
        "image": "images/citrus-clove-candle.png",
    },
]


def get_product_by_slug(slug):
    for product in PRODUCTS:
        if product["slug"] == slug:
            return product
    return None

#redirect
def welcome(request):
    return redirect("login")


def login_view(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        identifier = request.POST.get("identifier", "").strip()
        password = request.POST.get("password", "")
        next_url = request.POST.get("next") or request.GET.get("next") or ""

        user = None
        if identifier:
            user = User.objects.filter(username__iexact=identifier).first()
            if user is None:
                user = User.objects.filter(email__iexact=identifier).first()

        if user is None:
            messages.error(request, "No account found with that email or username.")
        else:
            authenticated_user = authenticate(request, username=user.username, password=password)
            if authenticated_user is None:
                messages.error(request, "Invalid password. Please try again.")
            else:
                auth_login(request, authenticated_user)
                messages.success(
                    request,
                    f"Welcome back, {authenticated_user.first_name or authenticated_user.username}."
                )

                if next_url and url_has_allowed_host_and_scheme(
                    next_url,
                    allowed_hosts={request.get_host()},
                    require_https=request.is_secure(),
                ):
                    return redirect(next_url)
                return redirect("home")

        return render(request, "login.html", {
            "identifier": identifier,
            "next": next_url,
        })

    return render(request, "login.html", {
        "next": request.GET.get("next", ""),
    })


def register_view(request):
    if request.user.is_authenticated:
        return redirect("home")

    form_data = {
        "first_name": "",
        "last_name": "",
        "username": "",
        "email": "",
    }

    if request.method == "POST":
        form_data = {
            "first_name": request.POST.get("first_name", "").strip(),
            "last_name": request.POST.get("last_name", "").strip(),
            "username": request.POST.get("username", "").strip(),
            "email": request.POST.get("email", "").strip(),
        }
        password = request.POST.get("password", "")
        confirm_password = request.POST.get("confirm_password", "")

        has_error = False

        if not all(form_data.values()) or not password or not confirm_password:
            messages.error(request, "Please fill in all required fields.")
            has_error = True

        if form_data["username"] and User.objects.filter(username__iexact=form_data["username"]).exists():
            messages.error(request, "That username already exists.")
            has_error = True

        if form_data["email"] and User.objects.filter(email__iexact=form_data["email"]).exists():
            messages.error(request, "That email already exists.")
            has_error = True

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            has_error = True

        if not has_error:
            User.objects.create_user(
                username=form_data["username"],
                email=form_data["email"],
                password=password,
                first_name=form_data["first_name"],
                last_name=form_data["last_name"],
            )
            messages.success(request, "Registration successful. Please log in.")
            return redirect("login")

    return render(request, "register.html", {
        "form_data": form_data,
    })


@login_required
def logout_view(request):
    auth_logout(request)
    messages.success(request, "You have been logged out.")
    return redirect("login")


@login_required
def home(request):
    return render(request, "home.html", {
            "featured_products": PRODUCTS[:3],
            "store_name": "Glowly Handcrafted Candles",
            "tagline": "Small-batch candles crafted for calm rooms and warm routines.",
            "highlight_count": len(PRODUCTS),
        })

@login_required
def about(request):
    return render(request, "about.html", {
        "story": "Glowly Handcrafted Candles is a small-batch candle studio focused on clean ingredients, cozy scents, and thoughtful gifting.",
    })


@login_required
def contact(request):
    submitted = False

    if request.method == "POST":
        submitted = True

    return render(request, "contact.html", {
        "submitted": submitted,
    })


@login_required
def products(request):
    return render(request, "products.html", {
        "products": PRODUCTS,
    })


@login_required
def product_detail(request, slug):
    product = get_product_by_slug(slug)

    if product is None:
        raise Http404("Product not found")

    return render(request, "product_detail.html", {
        "product": product,
        "related_products": [item for item in PRODUCTS if item["slug"] != slug][:2],
    })

@login_required
def student(request):

    students = [
        {
            "name": "Ram",
            "age": 20,
            "course": "BSc CSIT"
        },
        {
            "name": "Hari",
            "age": 21,
            "course": "BCA"
        },
        {
            "name": "Sita",
            "age": 19,
            "course": "BIT"
        }
    ]

    return render(request, "students.html", {
        "students": students
    })

def student_info(request,id,name):
    return HttpResponse(f"Student ID: {id} Student Name: {name}")

def search(request):
    name=request.GET.get("name")
    return HttpResponse(f"Searching for name: {name}")