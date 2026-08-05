from django.shortcuts import render, redirect
from django.http import Http404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

# -----------------------------
# Product Data
# -----------------------------
PRODUCTS = [
    {
        "slug": "amber-vanilla-candle",
        "name": "Amber Vanilla Candle",
        "price": 24,
        "image": "images/amber-vanilla-candle.png",
        "description": "Warm vanilla bean, amber resin, and a soft hint of sandalwood.",
        "details": "Hand-poured soy wax with a clean burn and a 40-hour glow.",
        "notes": ["Soy wax", "Cotton wick", "40-hour burn"],
    },
    {
        "slug": "lavender-moon-candle",
        "name": "Lavender Moon Candle",
        "price": 22,
        "image": "images/lavender-moon-candle.svg",
        "description": "Relaxing lavender, chamomile, and a touch of fresh linen.",
        "details": "Designed for calm evenings, baths, and slow Sunday resets.",
        "notes": ["Relaxing aroma", "Natural oils", "Gift-ready jar"],
    },
    {
        "slug": "citrus-clove-candle",
        "name": "Citrus Clove Candle",
        "price": 26,
        "image": "images/citrus-clove-candle.png",
        "description": "Bright citrus peel balanced with clove and cedarwood spice.",
        "details": "A lively seasonal blend that feels fresh without losing warmth.",
        "notes": ["Seasonal favorite", "Phthalate-free fragrance", "Eco-friendly packaging"],
    },
]


def get_product_by_slug(slug):
    for product in PRODUCTS:
        if product["slug"] == slug:
            return product
    return None


# -----------------------------
# Authentication
# -----------------------------

def login_view(request):

    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("home")

        return render(request, "login.html", {
            "error": "Invalid username or password."
        })

    return render(request, "login.html")


def register_view(request):

    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":

        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm = request.POST.get("confirm_password")

        if password != confirm:
            return render(request, "register.html", {
                "error": "Passwords do not match."
            })

        if User.objects.filter(username=username).exists():
            return render(request, "register.html", {
                "error": "Username already exists."
            })

        if User.objects.filter(email=email).exists():
            return render(request, "register.html", {
                "error": "Email already exists."
            })

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
        )

        login(request, user)

        return redirect("home")

    return render(request, "register.html")


def logout_view(request):
    logout(request)
    return redirect("login")


def welcome(request):
    return redirect("home")


@login_required
def home(request):
    return render(request, "home.html", {
        "featured_products": PRODUCTS,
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
def products(request):
    return render(request, "products.html", {
        "products": PRODUCTS,
    })


@login_required
def product_detail(request, slug):

    product = get_product_by_slug(slug)

    if not product:
        raise Http404("Product not found")

    return render(request, "product_detail.html", {
        "product": product,
        "related_products": [
            p for p in PRODUCTS if p["slug"] != slug
        ][:2],
    })


@login_required
def contact(request):

    submitted = False

    if request.method == "POST":
        submitted = True

    return render(request, "contact.html", {
        "submitted": submitted
    }) 