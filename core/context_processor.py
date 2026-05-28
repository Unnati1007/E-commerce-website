from core.models import ProductReview, Product, Category,Vendor, CartOrder, CartOrderItems, ProductImages, wishlists, Address


def default(request):
    categories = Category.objects.all()
    return {
        'categories': categories,
    }