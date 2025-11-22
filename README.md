# StockMaster - Inventory Management System

A comprehensive Django-based inventory management system with multi-warehouse support, stock tracking, and REST API.

## Features

- ✅ **Product Management**: Add, edit, and manage products with images
- ✅ **Multi-Warehouse Support**: Manage multiple warehouses and locations
- ✅ **Stock Operations**:
  - Receipts (Incoming Stock)
  - Deliveries (Outgoing Stock)
  - Internal Transfers
  - Stock Adjustments
- ✅ **Stock Ledger**: Complete audit trail of all stock movements
- ✅ **Dashboard**: Real-time KPIs and overview
- ✅ **REST API**: Full API with JWT authentication
- ✅ **User Authentication**: Signup, login, password reset
- ✅ **Role-Based Access**: Manager and Warehouse Staff roles

## Technology Stack

- **Backend**: Django 5.2.8, Django REST Framework
- **Database**: SQLite (Development) / PostgreSQL (Production)
- **Authentication**: JWT (SimpleJWT)
- **Frontend**: Django Templates + Bootstrap 5
- **API Documentation**: DRF Spectacular (planned)

## Installation

### Prerequisites

- Python 3.12+
- pip
- PostgreSQL (for production)

### Setup Steps

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Devansh2906/StockMaster.git
   cd StockMaster
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # or
   source venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**:
   ```bash
   python manage.py migrate
   ```

5. **Create superuser**:
   ```bash
   python manage.py createsuperuser
   ```

6. **Populate sample data** (optional):
   ```bash
   python manage.py populate_sample_data
   ```

7. **Run development server**:
   ```bash
   python manage.py runserver
   ```

8. **Access the application**:
   - Web Interface: http://127.0.0.1:8000
   - Admin Panel: http://127.0.0.1:8000/admin
   - API: http://127.0.0.1:8000/api/

## Default Credentials (Sample Data)

After running `populate_sample_data`:
- **Email**: gajjarhardik@gmail.com
- **Password**: Test@123

## Project Structure

```
StockMaster/
├── apps/
│   ├── accounts/          # User authentication & profiles
│   ├── products/          # Product management
│   ├── inventory/         # Warehouses, locations, stock
│   ├── receipts/          # Incoming stock
│   ├── deliveries/       # Outgoing stock
│   ├── transfers/        # Internal transfers
│   ├── adjustments/      # Stock adjustments
│   ├── history/          # Stock movement history
│   ├── dashboard/        # Dashboard views
│   └── api/              # REST API
├── templates/             # HTML templates
├── static/               # Static files (CSS, JS)
├── media/                # Uploaded files (products images)
├── images/                # Sample product images
├── stockmaster/          # Main project settings
└── manage.py
```

## API Endpoints

### Authentication
- `POST /api/token/` - Get JWT token
- `POST /api/token/refresh/` - Refresh JWT token

### Resources
- `GET /api/products/` - List products
- `GET /api/receipts/` - List receipts
- `GET /api/deliveries/` - List deliveries
- `GET /api/transfers/` - List transfers
- `GET /api/adjustments/` - List adjustments
- `GET /api/stock/` - List stock levels
- `GET /api/moves/` - Stock movement history
- `GET /api/dashboard/` - Dashboard summary

## Usage

### Adding Products
1. Navigate to **Products** → **Add Product**
2. Fill in product details (name, SKU, category, etc.)
3. Upload product image (optional)
4. Save - product appears in products list

### Creating Receipts (Incoming Stock)
1. Navigate to **Operations** → **Receipts** → **New Receipt**
2. Select warehouse and location
3. Add items (products and quantities)
4. Save as Draft
5. Mark as Ready
6. Validate to update stock

### Creating Deliveries (Outgoing Stock)
1. Navigate to **Operations** → **Deliveries** → **New Delivery**
2. Select warehouse and customer
3. Add items
4. Mark as Picking → Ready
5. Validate to decrease stock

### Stock Transfers
1. Navigate to **Operations** → **Transfers** → **New Transfer**
2. Select source and destination warehouses
3. Add items to transfer
4. Mark as Waiting
5. Validate to move stock

## Development

### Running Tests
```bash
python manage.py test
```

### Creating Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Collecting Static Files
```bash
python manage.py collectstatic
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.

## Author

**Devansh2906**
- GitHub: [@Devansh2906](https://github.com/Devansh2906)

## Acknowledgments

- Django Community
- Bootstrap for UI components
- All contributors and users
