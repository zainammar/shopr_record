from django.urls import path
from . import views
from . import petty_cash

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),

    # Product Catalog
    path('products/', views.products_view, name='products'),
    path('products/<int:pk>/edit/', views.edit_product, name='edit_product'),
    path('products/<int:pk>/delete/', views.delete_product, name='delete_product'),
    path('api/products/', views.products_json, name='products_json'),

    # Invoices
    path('invoice/new/', views.create_invoice, name='create_invoice'),
    path('invoice/<int:pk>/', views.invoice_detail, name='invoice_detail'),
    path('invoice/<int:pk>/edit/', views.edit_invoice, name='edit_invoice'),
    path('invoice/<int:pk>/delete/', views.delete_invoice, name='delete_invoice'),
    path('invoice/<int:pk>/pdf/', views.download_pdf, name='download_pdf'),

    # Invoice payments
    path('invoices/<int:pk>/payment/', views.add_payment, name='add_payment'),
    path('payments/<int:pk>/delete/', views.delete_payment, name='delete_payment'),

    # Petty Cash
    path('petty-cash/', petty_cash.petty_cash_view, name='petty_cash'),
    path('petty-cash/<int:pk>/delete/', petty_cash.delete_petty_cash, name='delete_petty_cash'),

    # Profile & Logo Settings
    path('settings/', views.profile_settings, name='profile_settings'),

    # Reports
    path('reports/', views.monthly_report, name='monthly_report'),
    path('reports/pdf/', views.report_pdf, name='report_pdf'),

    # Payment proof
    path('payment-proof/', views.upload_payment_proof, name='upload_payment_proof'),
]
