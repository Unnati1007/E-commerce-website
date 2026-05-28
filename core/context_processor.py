from core.models import ProductReview, Product, Category,Vendor, CartOrder, CartOrderItems, ProductImages, wishlists, Address


def default(request):
    categories = Category.objects.all() #fetch all categories from db
    return {
        'categories': categories,   #inject it into every template
    }