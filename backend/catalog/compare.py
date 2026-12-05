from django.utils.text import slugify

SESSION_KEY = "refresh_compare_slugs"
MAX_COMPARE_PRODUCTS = 4


class CompareError(Exception):
    pass


def get_slugs(request):
    return request.session.get(SESSION_KEY, [])


def toggle_product(request, slug):
    from .models import Product

    live_slugs = set(Product.objects.filter(slug__in=get_slugs(request), is_active=True).values_list("slug", flat=True))
    slugs = [item for item in get_slugs(request) if item in live_slugs]
    if slug in slugs:
        slugs.remove(slug)
        added = False
    else:
        if not Product.objects.filter(slug=slug, is_active=True).exists():
            raise CompareError("محصول موردنظر در دسترس نیست.")
        if len(slugs) >= MAX_COMPARE_PRODUCTS:
            raise CompareError(f"حداکثر {MAX_COMPARE_PRODUCTS} محصول قابل مقایسه است.")
        slugs.append(slug)
        added = True
    request.session[SESSION_KEY] = slugs
    return {"added": added, "count": len(slugs), "slugs": slugs}


def get_products(request):
    from .models import Product

    slugs = get_slugs(request)
    by_slug = {item.slug: item for item in Product.objects.filter(slug__in=slugs, is_active=True)}
    return [by_slug[slug] for slug in slugs if slug in by_slug]


def clear(request):
    request.session[SESSION_KEY] = []
