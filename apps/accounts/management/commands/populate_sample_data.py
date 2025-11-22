"""
Management command to populate sample data for testing
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from django.conf import settings
from datetime import date, timedelta
from decimal import Decimal
import random
import os
import shutil

from apps.accounts.models import UserProfile
from apps.products.models import Product, Category
from apps.inventory.models import Warehouse, Location, Stock
from apps.receipts.models import Receipt, ReceiptLine
from apps.deliveries.models import Delivery, DeliveryLine
from apps.transfers.models import InternalTransfer, TransferLine
from apps.adjustments.models import StockAdjustment


class Command(BaseCommand):
    help = 'Populate database with sample data'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')
        
        # Create or get user
        user, created = User.objects.get_or_create(
            email='gajjarhardik@gmail.com',
            defaults={
                'username': 'gajjarhardik@gmail.com',
                'first_name': 'Hardik',
                'last_name': 'Gajjar',
                'is_active': True,
                'is_staff': True,
            }
        )
        if created:
            user.set_password('Test@123')
            user.save()
            self.stdout.write(self.style.SUCCESS(f'Created user: {user.email}'))
        else:
            user.set_password('Test@123')
            user.save()
            self.stdout.write(self.style.SUCCESS(f'Updated user: {user.email}'))
        
        # Create/update profile
        profile, _ = UserProfile.objects.get_or_create(
            user=user,
            defaults={'role': 'manager', 'phone': '+1234567890'}
        )
        profile.role = 'manager'
        profile.save()
        
        # Create Categories
        categories = []
        category_names = ['Electronics', 'Clothing', 'Food & Beverages', 'Furniture', 'Tools', 'Books', 'Sports', 'Toys']
        for cat_name in category_names:
            cat, _ = Category.objects.get_or_create(name=cat_name)
            categories.append(cat)
            self.stdout.write(f'Created category: {cat_name}')
        
        # Map images to products
        image_files = [
            '360_F_336366060_q2SscDAAfVM5Spyj3l9lqpFRpzv5HEUx.webp',
            '360_F_971659391_qAHpR8cP4EQkjIvByzjPRut6z0UhUyur.webp',
            'blue and White Modern Business Card.jpg',
            'e-waste-electronic-computer-circuit-cpu-chip-mainboard-core-processor-electronics-device-concept-of-data-hardware-technician-and-technology-free-photo.webp',
            'modern-electronics-store-showcasing-various-devices-and-accessories-on-display-shelves-photo.webp',
            'obsolete-computer-electronics-equipment-for-recycling.webp',
            'online-shopping-concept-about-electronics-and-gadgets-in-modern-promotion-period-of-new-models-consist-of-phone-vr-headphone-with-drone-and-credit-card-on-green-background-realistic-3d-rendering-photo.webp',
            'used-phones-and-electronics-ecological-danger-photo.webp',
        ]
        
        # Create products directory if it doesn't exist
        products_dir = os.path.join(settings.MEDIA_ROOT, 'products')
        os.makedirs(products_dir, exist_ok=True)
        
        # Create Products
        products = []
        product_data = [
            ('Laptop Pro 15"', 'LAP-001', 'Electronics', 'pcs', 50, 'e-waste-electronic-computer-circuit-cpu-chip-mainboard-core-processor-electronics-device-concept-of-data-hardware-technician-and-technology-free-photo.webp'),
            ('Wireless Mouse', 'MOU-001', 'Electronics', 'pcs', 200, 'modern-electronics-store-showcasing-various-devices-and-accessories-on-display-shelves-photo.webp'),
            ('USB-C Cable', 'CAB-001', 'Electronics', 'pcs', 500, 'online-shopping-concept-about-electronics-and-gadgets-in-modern-promotion-period-of-new-models-consist-of-phone-vr-headphone-with-drone-and-credit-card-on-green-background-realistic-3d-rendering-photo.webp'),
            ('T-Shirt Blue', 'TSH-001', 'Clothing', 'pcs', 150, '360_F_336366060_q2SscDAAfVM5Spyj3l9lqpFRpzv5HEUx.webp'),
            ('Jeans Denim', 'JEA-001', 'Clothing', 'pcs', 100, '360_F_971659391_qAHpR8cP4EQkjIvByzjPRut6z0UhUyur.webp'),
            ('Coffee Beans 1kg', 'COF-001', 'Food & Beverages', 'kg', 80, 'blue and White Modern Business Card.jpg'),
            ('Chocolate Bar', 'CHO-001', 'Food & Beverages', 'pcs', 300, 'obsolete-computer-electronics-equipment-for-recycling.webp'),
            ('Office Chair', 'CHA-001', 'Furniture', 'pcs', 30, 'used-phones-and-electronics-ecological-danger-photo.webp'),
            ('Desk Lamp', 'LAM-001', 'Furniture', 'pcs', 60, 'e-waste-electronic-computer-circuit-cpu-chip-mainboard-core-processor-electronics-device-concept-of-data-hardware-technician-and-technology-free-photo.webp'),
            ('Screwdriver Set', 'SCR-001', 'Tools', 'sets', 40, 'modern-electronics-store-showcasing-various-devices-and-accessories-on-display-shelves-photo.webp'),
            ('Hammer', 'HAM-001', 'Tools', 'pcs', 50, 'online-shopping-concept-about-electronics-and-gadgets-in-modern-promotion-period-of-new-models-consist-of-phone-vr-headphone-with-drone-and-credit-card-on-green-background-realistic-3d-rendering-photo.webp'),
            ('Python Book', 'BOO-001', 'Books', 'pcs', 70, '360_F_336366060_q2SscDAAfVM5Spyj3l9lqpFRpzv5HEUx.webp'),
            ('Basketball', 'BAS-001', 'Sports', 'pcs', 25, '360_F_971659391_qAHpR8cP4EQkjIvByzjPRut6z0UhUyur.webp'),
            ('Action Figure', 'TOY-001', 'Toys', 'pcs', 100, 'blue and White Modern Business Card.jpg'),
        ]
        
        images_dir = os.path.join(settings.BASE_DIR, 'images')
        
        for name, sku, cat_name, uom, stock_qty, image_filename in product_data:
            category = next((c for c in categories if c.name == cat_name), categories[0])
            
            # Copy image to media/products/
            image_path = None
            source_image = os.path.join(images_dir, image_filename)
            if os.path.exists(source_image):
                # Create a unique filename for the product
                file_ext = os.path.splitext(image_filename)[1]
                dest_filename = f"{sku}{file_ext}"
                dest_path = os.path.join(products_dir, dest_filename)
                shutil.copy2(source_image, dest_path)
                image_path = f'products/{dest_filename}'
            
            product, created = Product.objects.get_or_create(
                sku=sku,
                defaults={
                    'name': name,
                    'category': category,
                    'unit_of_measure': uom,
                    'is_active': True,
                }
            )
            
            # Update image if it exists
            if image_path and (created or not product.image):
                product.image = image_path
                product.save()
            
            products.append(product)
            self.stdout.write(f'Created product: {name} ({sku})' + (f' with image' if image_path else ''))
        
        # Create Warehouses
        warehouses = []
        warehouse_data = [
            ('Main Warehouse', 'WH-001', '123 Main St, City', 'John Doe', '+1-555-0101'),
            ('North Warehouse', 'WH-002', '456 North Ave, City', 'Jane Smith', '+1-555-0102'),
            ('South Warehouse', 'WH-003', '789 South Blvd, City', 'Bob Johnson', '+1-555-0103'),
        ]
        
        for name, code, address, contact, phone in warehouse_data:
            warehouse, _ = Warehouse.objects.get_or_create(
                code=code,
                defaults={
                    'name': name,
                    'address': address,
                    'contact_person': contact,
                    'phone': phone,
                    'is_active': True,
                }
            )
            warehouses.append(warehouse)
            self.stdout.write(f'Created warehouse: {name}')
        
        # Create Locations for each warehouse
        locations = []
        location_names = ['A1', 'A2', 'B1', 'B2', 'C1']
        for warehouse in warehouses:
            for loc_name in location_names:
                location, _ = Location.objects.get_or_create(
                    warehouse=warehouse,
                    code=f'{warehouse.code}-{loc_name}',
                    defaults={
                        'name': f'{warehouse.name} - {loc_name}',
                        'description': f'Location {loc_name} in {warehouse.name}',
                        'is_active': True,
                    }
                )
                locations.append(location)
        
        self.stdout.write(f'Created {len(locations)} locations')
        
        # Create Stock (random quantities)
        main_warehouse = warehouses[0]
        main_location = next((l for l in locations if l.warehouse == main_warehouse), None)
        
        for product in products:
            # Add stock to main warehouse
            stock, _ = Stock.objects.get_or_create(
                product=product,
                warehouse=main_warehouse,
                location=main_location,
                defaults={'quantity': 0}
            )
            # Set random quantity
            stock.quantity = Decimal(random.randint(50, 500))
            stock.save()
            self.stdout.write(f'Added stock: {product.name} - {stock.quantity} {product.unit_of_measure}')
        
        # Create some Receipts
        suppliers = ['ABC Suppliers', 'XYZ Corp', 'Global Imports', 'Local Distributors']
        for i in range(5):
            receipt = Receipt.objects.create(
                supplier=random.choice(suppliers),
                warehouse=main_warehouse,
                location=main_location,
                expected_date=date.today() + timedelta(days=random.randint(-30, 30)),
                status=random.choice(['draft', 'ready', 'done']),
                notes=f'Sample receipt {i+1}',
                created_by=user,
            )
            
            # Add 2-4 line items
            num_items = random.randint(2, 4)
            selected_products = random.sample(products, num_items)
            for product in selected_products:
                ReceiptLine.objects.create(
                    receipt=receipt,
                    product=product,
                    quantity=Decimal(random.randint(10, 100)),
                    unit_price=Decimal(random.uniform(10, 500)).quantize(Decimal('0.01')),
                )
            
            self.stdout.write(f'Created receipt: {receipt.receipt_number}')
        
        # Create some Deliveries
        customers = ['Customer A', 'Customer B', 'Customer C', 'Retail Store', 'Online Shop']
        for i in range(4):
            delivery = Delivery.objects.create(
                customer=random.choice(customers),
                warehouse=main_warehouse,
                location=main_location,
                delivery_date=date.today() + timedelta(days=random.randint(-20, 20)),
                status=random.choice(['draft', 'picking', 'ready', 'done']),
                notes=f'Sample delivery {i+1}',
                created_by=user,
            )
            
            # Add 1-3 line items
            num_items = random.randint(1, 3)
            selected_products = random.sample(products, num_items)
            for product in selected_products:
                DeliveryLine.objects.create(
                    delivery=delivery,
                    product=product,
                    quantity=Decimal(random.randint(5, 50)),
                )
            
            self.stdout.write(f'Created delivery: {delivery.delivery_number}')
        
        # Create some Transfers
        for i in range(3):
            source_wh = random.choice(warehouses)
            dest_wh = random.choice([w for w in warehouses if w != source_wh])
            source_loc = next((l for l in locations if l.warehouse == source_wh), None)
            dest_loc = next((l for l in locations if l.warehouse == dest_wh), None)
            
            transfer = InternalTransfer.objects.create(
                source_warehouse=source_wh,
                source_location=source_loc,
                destination_warehouse=dest_wh,
                destination_location=dest_loc,
                scheduled_date=date.today() + timedelta(days=random.randint(-10, 10)),
                status=random.choice(['draft', 'waiting', 'done']),
                notes=f'Sample transfer {i+1}',
                created_by=user,
            )
            
            # Add 1-2 line items
            num_items = random.randint(1, 2)
            selected_products = random.sample(products, num_items)
            for product in selected_products:
                TransferLine.objects.create(
                    transfer=transfer,
                    product=product,
                    quantity=Decimal(random.randint(10, 50)),
                )
            
            self.stdout.write(f'Created transfer: {transfer.transfer_number}')
        
        # Create some Adjustments
        reasons = ['damaged', 'expired', 'found', 'theft', 'miscount']
        for i in range(3):
            product = random.choice(products)
            # Get recorded quantity from stock
            try:
                stock = Stock.objects.get(
                    product=product,
                    warehouse=main_warehouse,
                    location=main_location
                )
                recorded_qty = stock.quantity
            except Stock.DoesNotExist:
                recorded_qty = Decimal(0)
            
            counted_qty = Decimal(random.randint(40, 60))
            adjustment = StockAdjustment.objects.create(
                product=product,
                warehouse=main_warehouse,
                location=main_location,
                recorded_quantity=recorded_qty,
                counted_quantity=counted_qty,
                difference=counted_qty - recorded_qty,
                reason=random.choice(reasons),
                notes=f'Sample adjustment {i+1}',
                created_by=user,
            )
            self.stdout.write(f'Created adjustment: {adjustment.adjustment_number}')
        
        self.stdout.write(self.style.SUCCESS('\n✅ Sample data created successfully!'))
        self.stdout.write(f'\nLogin credentials:')
        self.stdout.write(f'  Email: gajjarhardik@gmail.com')
        self.stdout.write(f'  Password: Test@123')

