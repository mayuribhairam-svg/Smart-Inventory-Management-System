"""AI Service - AI Assistant for inventory queries"""
from django.conf import settings
from inventory.services import InventoryIntelligenceService
from forecasting.services import ForecastingService
from dashboard.services import DashboardService
from products.models import Product
from sales.models import Sale
from purchases.models import Purchase
from django.db.models import Sum, F


class AIService:
    """AI Service for natural language inventory queries"""
    
    def __init__(self, company):
        self.company = company
        self.inventory_service = InventoryIntelligenceService(company)
        self.forecasting_service = ForecastingService(company)
        self.dashboard_service = DashboardService(company)
        self.has_openai = bool(settings.OPENAI_API_KEY)
    
    def process_query(self, query):
        """Process user query and return response"""
        query_lower = query.lower()
        
        # Pattern matching for common queries
        if 'low stock' in query_lower or 'low in stock' in query_lower:
            return self._get_low_stock_response()
        
        elif 'out of stock' in query_lower:
            return self._get_out_of_stock_response()
        
        elif 'inventory value' in query_lower or 'stock value' in query_lower:
            return self._get_inventory_value_response()
        
        elif 'top selling' in query_lower or 'best selling' in query_lower or 'sold the most' in query_lower:
            return self._get_top_selling_response()
        
        elif 'total products' in query_lower or 'how many products' in query_lower:
            return self._get_total_products_response()
        
        elif 'restock' in query_lower or 'purchase' in query_lower or 'buy' in query_lower:
            return self._get_restock_recommendations()
        
        elif 'sales' in query_lower and ('month' in query_lower or 'total' in query_lower):
            return self._get_sales_summary()
        
        else:
            return self._get_fallback_response(query)
    
    def _get_low_stock_response(self):
        """Get low stock products"""
        products = self.inventory_service.get_low_stock_products()[:10]
        
        if not products:
            return {
                'success': True,
                'message': 'All products have healthy stock levels.',
                'data': []
            }
        
        product_list = [
            f"{p.product_name} - {p.current_quantity} units (Min: {p.minimum_quantity})"
            for p in products
        ]
        
        return {
            'success': True,
            'message': f'Found {len(products)} products with low stock:\n\n' + '\n'.join(product_list),
            'data': [{'name': p.product_name, 'quantity': p.current_quantity} for p in products]
        }
    
    def _get_out_of_stock_response(self):
        """Get out of stock products"""
        products = self.inventory_service.get_out_of_stock_products()
        
        if not products:
            return {
                'success': True,
                'message': 'No products are currently out of stock.',
                'data': []
            }
        
        product_list = [p.product_name for p in products]
        
        return {
            'success': True,
            'message': f'{len(products)} products are out of stock:\n\n' + '\n'.join(product_list),
            'data': [{'name': p.product_name} for p in products]
        }
    
    def _get_inventory_value_response(self):
        """Get total inventory value"""
        value = self.inventory_service.get_inventory_value()
        
        return {
            'success': True,
            'message': f'Your current inventory value is ₹{value:,.2f}',
            'data': {'value': value}
        }
    
    def _get_top_selling_response(self):
        """Get top selling products"""
        top_products = self.dashboard_service.get_top_products(limit=5)
        
        if not top_products:
            return {
                'success': True,
                'message': 'No sales data available yet.',
                'data': []
            }
        
        product_list = [
            f"{p['product__product_name']} - {p['total_sold']} units sold"
            for p in top_products
        ]
        
        return {
            'success': True,
            'message': f'Top selling products in the last 30 days:\n\n' + '\n'.join(product_list),
            'data': top_products
        }
    
    def _get_total_products_response(self):
        """Get total products count"""
        count = Product.objects.filter(company=self.company, is_active=True).count()
        
        return {
            'success': True,
            'message': f'You have {count} active products in your inventory.',
            'data': {'count': count}
        }
    
    def _get_restock_recommendations(self):
        """Get products that need restocking"""
        products = self.inventory_service.get_low_stock_products()[:5]
        
        if not products:
            return {
                'success': True,
                'message': 'No products require immediate restocking.',
                'data': []
            }
        
        recommendations = []
        for product in products:
            recommended_qty = self.inventory_service.calculate_recommended_purchase(product)
            recommendations.append(
                f"{product.product_name} - Current: {product.current_quantity}, "
                f"Recommended purchase: {recommended_qty} units"
            )
        
        return {
            'success': True,
            'message': f'Restock recommendations:\n\n' + '\n'.join(recommendations),
            'data': recommendations
        }
    
    def _get_sales_summary(self):
        """Get sales summary"""
        metrics = self.dashboard_service.get_metrics()
        
        return {
            'success': True,
            'message': f"Today's sales: ₹{metrics['today_sales_amount']:,.2f} "
                      f"({metrics['today_orders_count']} orders)",
            'data': metrics
        }
    
    def _get_fallback_response(self, query):
        """Fallback response for unrecognized queries"""
        return {
            'success': True,
            'message': 'I can help you with:\n\n'
                      '• Low stock products\n'
                      '• Out of stock items\n'
                      '• Inventory value\n'
                      '• Top selling products\n'
                      '• Restock recommendations\n'
                      '• Sales summary\n\n'
                      'Try asking: "Which products are low in stock?"',
            'data': {}
        }
