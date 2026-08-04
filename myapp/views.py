from django.shortcuts import render, redirect
from django.views import View
from django.http import HttpResponse, Http404

PRODUCTS = [
    {
        "slug": "amber-vanilla-candle",
        "name": "Amber Vanilla Candle",
        "price": 24,
        "description": "Warm vanilla bean, amber resin, and a soft hint of sandalwood.",
        "details": "Hand-poured soy wax with a clean burn and a 40-hour glow.",
        "notes": ["Soy wax", "Cotton wick", "40-hour burn"],
    },
    {
        "slug": "lavender-moon-candle",
        "name": "Lavender Moon Candle",
        "price": 22,
        "description": "Relaxing lavender, chamomile, and a touch of fresh linen.",
        "details": "Designed for calm evenings, baths, and slow Sunday resets.",
        "notes": ["Relaxing aroma", "Natural oils", "Gift-ready jar"],
    },
    {
        "slug": "citrus-clove-candle",
        "name": "Citrus Clove Candle",
        "price": 26,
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

#redirect
def welcome(request):
    return redirect("home")

def home(request):
    return render(request, "home.html", {
            "featured_products": PRODUCTS[:3],
            "store_name": "Glowly Handcrafted Candles",
            "tagline": "Small-batch candles crafted for calm rooms and warm routines.",
            "highlight_count": len(PRODUCTS),
        })

def about(request):
    return render(request, "about.html", {
        "story": "Glowly Handcra is a small-batch candle studio focused on clean ingredients, cozy scents, and thoughtful gifting.",
    })


def contact(request):
    submitted = False

    if request.method == "POST":
        submitted = True

    return render(request, "contact.html", {
        "submitted": submitted,
    })


def products(request):
    return render(request, "products.html", {
        "products": PRODUCTS,
    })


def product_detail(request, slug):
    product = get_product_by_slug(slug)

    if product is None:
        raise Http404("Product not found")

    return render(request, "product_detail.html", {
        "product": product,
        "related_products": [item for item in PRODUCTS if item["slug"] != slug][:2],
    })


def login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        return render(request, "login.html", {
            "username": username,
            "signed_in": True,
        })
    return render(request, "login.html", {
        "signed_in": False,
    })


# Class Based Login View
class LoginView(View):

    def get(self, request):
        return render(request, "login.html")

    def post(self, request):
        username = request.POST.get("username")
        return HttpResponse(f"Welcome {username} (CBV)")