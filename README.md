# 🏢 Smart Inventory Management System

A production-ready Django-based inventory management system with AI-powered insights, forecasting, and real-time dashboard analytics.

## ✨ Features

### 🎯 Core Functionality
- **Multi-Company Support** - Complete company onboarding workflow
- **Product Management** - Beautiful CRUD forms with professional styling
- **Sales Tracking** - Record and analyze sales with detailed reports
- **Purchase Management** - Track purchases and supplier orders
- **Inventory Intelligence** - Real-time stock monitoring and alerts
- **AI Assistant** - Natural language queries for inventory insights
- **Forecasting** - Predictive analytics for demand planning
- **Reports & Analytics** - Comprehensive reporting with CSV export

### 🎨 Design Features
- **Animated Dashboard Cards** - Smooth fade-in, hover effects, and shimmer animations
- **Professional Forms** - Icon-integrated inputs with proper field grouping
- **Responsive Layout** - Mobile-friendly design system
- **Real-time Metrics** - Dynamic counts from SQLite database
- **Color-coded Status** - Visual indicators for stock health

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation

**Option 1: Automated Setup (Recommended)**
```bash
# Run the complete setup in one command
COMPLETE_SETUP_ALL.bat
```

**Option 2: Step-by-Step Setup**
```bash
# Step 1: Create database tables
1_MIGRATE.bat

# Step 2: Create demo user and company
2_SETUP.bat

# Step 3: Import sample products from CSV
3_IMPORT_CSV.bat

# Step 4: Start the server
4_RUN_SERVER.bat
```

### Access the Application

1. Open your browser and navigate to: `http://127.0.0.1:8000/`
2. Login with demo credentials:
   - **Email**: demo@smartstock.com
   - **Password**: demo123

## 📊 Dashboard Metrics

All dashboard values are pulled from the SQLite database in real-time:

- **Total Products** - Active product count
- **Total Inventory Units** - Sum of all stock quantities
- **Low Stock Items** - Products below buffer quantity
- **Out of Stock** - Products with zero quantity
- **Today's Sales** - Current day's total sales amount
- **Today's Orders** - Number of orders today
- **Inventory Value** - Total value of all stock
- **Days Coverage** - Estimated stock duration

### Dashboard Animations

✨ **Card Animations**:
- Fade-in animation on page load (staggered delay)
- Hover lift effect with enhanced shadow
- Icon scale and rotate on hover
- Shimmer effect sweep on hover
- Number count-up animation
- Pulse effect on icon background
- Gradient text for numbers

## 📁 Project Structure

```
d:\Smart Inventory Django\
├── accounts/              # Authentication & user management
├── companies/             # Company management & multi-tenancy
├── products/              # Product CRUD operations
├── sales/                 # Sales tracking & reports
├── purchases/             # Purchase management
├── inventory/             # Stock management & transactions
├── dashboard/             # Dashboard metrics & reports
├── forecasting/           # AI-powered demand forecasting
├── ai_agent/              # Natural language AI assistant
├── notifications/         # Alert system for low stock
├── static/
│   └── css/
│       ├── variables.css           # Design tokens
│       ├── base.css                # Base styles
│       ├── components.css          # Animated metric cards
│       ├── forms.css               # Professional form styles
│       ├── dashboard.css           # Dashboard-specific styles
│       ├── dashboard_layout.css    # Layout structure
│       └── landing_page.css        # Public website styles
├── templates/
│   ├── dashboard_base.html         # Dashboard layout
│   ├── public_base.html            # Public pages layout
│   ├── dashboard/
│   │   └── home.html               # Main dashboard
│   ├── products/
│   │   ├── list.html
│   │   └── form.html               # Styled product form
│   ├── reports/
│   │   ├── inventory_report.html
│   │   ├── sales_report.html
│   │   ├── purchase_report.html
│   │   └── low_stock_report.html
│   └── ...
├── db.sqlite3                      # SQLite database
├── manage.py                       # Django management script
├── quick_setup.py                  # Demo user/company creator
├── import_csv_data.py              # CSV data importer
└── README.md                       # This file
```

## 🗄️ Database Schema

**SQLite Tables**:
- `companies_company` - Company information
- `products_product` - Product catalog
- `products_category` - Product categories
- `sales_sale` - Sales transactions
- `purchases_purchase` - Purchase orders
- `inventory_inventorytransaction` - Stock movements
- `notifications_notification` - System alerts
- `auth_user` - User accounts

## 📥 CSV Import

### Supported CSV Format
```csv
Date,Product ID,Category,Inventory Level,Units Sold,Units Ordered,Price
2023-01-15,P0001,Groceries,120,45,0,299.99
```

### CSV Location
```
D:\Smart Inventory Django\smartstock-dark-neon-magic-bento\Smart_inventory_Backend\Dataset\retail_store_inventory_project.csv
```

### Import Process
The import script (`import_csv_data.py`):
1. Reads the CSV file
2. Creates categories automatically
3. Aggregates data by Product ID (averages stock and price)
4. Creates products with proper attributes
5. Links products to the demo company

**Imported Data**: 20 products across 5 categories (Groceries, Toys, Electronics, Furniture, Clothing)

## 📝 Product Form Features

The product form includes:

### Basic Information Section
- Product Name (with package icon)
- SKU / Product Code (with tag icon)
- Description (with file text icon)
- Category dropdown

### Pricing Section
- Unit Price (with currency icon)
- Selling Price (with tag icon)
- Cost Price (with calculator icon)

### Inventory Section
- Current Quantity (with box icon)
- Buffer Quantity (warning threshold)
- Maximum Quantity

### Features
- ✅ Icon-integrated inputs
- ✅ Professional field grouping
- ✅ Proper validation
- ✅ Data saves to database
- ✅ Update and delete functionality
- ✅ Responsive design

## 📈 Reports Module

### Available Reports

1. **Inventory Report**
   - Current stock levels
   - Stock status indicators
   - Filter by category
   - CSV export

2. **Sales Report**
   - Sales by date range
   - Revenue analysis
   - Product performance
   - CSV export

3. **Purchase Report**
   - Purchase history
   - Supplier tracking
   - Cost analysis
   - CSV export

4. **Low Stock Report**
   - Items below buffer quantity
   - Reorder suggestions
   - Urgency indicators
   - CSV export

All reports support:
- Date range filtering
- Category filtering
- Export to CSV
- Print-friendly layout

## 🤖 AI Features

### AI Assistant
- Natural language queries: "Show me products with low stock"
- Inventory insights: "What's the total value of my inventory?"
- Forecasting: "Predict demand for next month"

### Forecasting Service
- Demand prediction
- Seasonal trend analysis
- Stock optimization suggestions
- Reorder point calculations

## 🎨 CSS Architecture

### Design System
```css
/* Variables (variables.css) */
--primary-blue: #3B82F6
--success-green: #10B981
--warning-orange: #F59E0B
--danger-red: #EF4444
--navy: #1E293B
```

### Animation System
```css
@keyframes fadeInUp { /* Card entrance */ }
@keyframes countUp { /* Number animation */ }
@keyframes pulse { /* Icon pulse effect */ }
@keyframes shimmer { /* Hover shimmer */ }
```

### Component Classes
- `.metric-card` - Animated dashboard cards
- `.stat-card` - Statistics display
- `.form-group` - Form field container
- `.btn-primary` - Primary action button
- `.card` - Content container

## 🔧 Development

### Running Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Creating Superuser
```bash
python manage.py createsuperuser
```

### Starting Development Server
```bash
python manage.py runserver
```

### Accessing Admin Panel
Navigate to `http://127.0.0.1:8000/admin/`

## 🐛 Troubleshooting

### Server Won't Start
- Check if port 8000 is already in use
- Run migrations again
- Verify Python is installed correctly

### CSV Import Fails
- Check CSV file path exists
- Verify demo company was created (run 2_SETUP.bat)
- Check CSV file encoding (UTF-8 required)

### Login Issues
- Run setup again: `2_SETUP.bat`
- Use exact credentials: demo@smartstock.com / demo123
- Clear browser cache

### Database Errors
- Delete `db.sqlite3` and run migrations again
- Run `1_MIGRATE.bat` followed by `2_SETUP.bat`

### Forms Not Saving
- Check browser console for JavaScript errors
- Verify all required fields are filled
- Check CSRF token is present

## 📚 Additional Documentation

- `SETUP_INSTRUCTIONS.txt` - Detailed setup guide
- `COMMANDS.txt` - Django management commands
- `CSV_IMPORT_README.txt` - CSV import details
- `IMPORT_GUIDE.txt` - Data import guide

## 🎯 Key Features Verification

✅ **Product Form**: Professional design with icons and proper alignment
✅ **Data Persistence**: All forms save to SQLite database
✅ **Dashboard Metrics**: Dynamic counts from database (no static values)
✅ **Product CRUD**: Create, update, and delete functionality
✅ **Reports**: All report pages working with real data
✅ **Database**: Complete SQLite implementation
✅ **CSV Import**: 20 products from retail_store_inventory_project.csv
✅ **Animations**: Dashboard cards with smooth animations
✅ **Responsive**: Mobile-friendly design

## 📊 Tech Stack

- **Backend**: Django 4.x
- **Database**: SQLite 3
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Icons**: Bootstrap Icons
- **Authentication**: Django Auth
- **Reports**: Django QuerySets with CSV export
- **AI**: Custom forecasting algorithms

## 🚀 Production Deployment

For production deployment:

1. Change `DEBUG = False` in settings.py
2. Set proper `ALLOWED_HOSTS`
3. Use PostgreSQL instead of SQLite
4. Configure static files with WhiteNoise or CDN
5. Set up proper SECRET_KEY
6. Enable HTTPS
7. Configure email backend for notifications

## 📄 License

This project is proprietary software. All rights reserved.

## 👨‍💻 Support

For issues or questions:
1. Check the troubleshooting section above
2. Review additional documentation files
3. Check Django logs in console output

---

**Built with ❤️ using Django** | **Database: SQLite** | **Design: Custom CSS**
