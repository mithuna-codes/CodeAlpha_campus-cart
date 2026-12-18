from django.core.management.base import BaseCommand
from shop.models import Product
class Command(BaseCommand):
    help = "Add sample products to the store"
    def handle(self, *args, **kwargs):
        samples = [
            ("Everyday Backpack", "A durable backpack for college and travel.", "899.00", 20),
            ("Wireless Headphones", "Comfortable headphones for music and study.", "1499.00", 15),
            ("Desk Lamp", "LED desk lamp with adjustable neck.", "649.00", 25),
            ("Steel Water Bottle", "Reusable insulated bottle.", "399.00", 30),
            ("Notebook Set", "Set of three ruled notebooks.", "199.00", 50),
            ("Classic Wrist Watch", "Minimal everyday wrist watch.", "1199.00", 12),
        ]
        for name, desc, price, stock in samples:
            Product.objects.get_or_create(name=name, defaults={"description":desc,"price":price,"stock":stock})
        self.stdout.write(self.style.SUCCESS("Sample products added."))
