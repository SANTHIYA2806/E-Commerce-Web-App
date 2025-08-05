from django.core.management.base import BaseCommand
from elasticsearch import Elasticsearch
from accounts.models import Product  # Adjust this import if Product model is elsewhere

class Command(BaseCommand):
    help = 'Sync products to Elasticsearch'

    def handle(self, *args, **kwargs):
        # Connect to Elasticsearch
        es = Elasticsearch(
            "https://localhost:9200",
            basic_auth=("elastic", "rMcJ6RvxFbSDrA8NsInK"),
            verify_certs=False
        )

        # Index each product
        for product in Product.objects.all():
            try:
                doc = {
    "name": product.name,
    "description": product.description,
    "price": float(product.price),     # Ensure it's a number
    "quantity": product.quantity,
    "image": product.image.url,
    "category": product.category.name if product.category else "Uncategorized"
}


                # Index into Elasticsearch
                es.index(index="products", id=product.id, document=doc)
                self.stdout.write(self.style.SUCCESS(f'Indexed: {product.name}'))

            except Exception as e:
                self.stderr.write(self.style.ERROR(f"Failed to index product '{product.name}': {e}"))
