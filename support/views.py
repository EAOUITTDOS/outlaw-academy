from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.db import connection
from django.conf import settings
from channels.layers import get_channel_layer


@staff_member_required
def system_health(request):
    """
    System Health Dashboard - Monitor database, terminal, and payments status.
    Superuser/Staff login required.
    """
    
    # Check Database
    database_status = "OFFLINE"
    database_message = "Connection failed"
    try:
        connection.ensure_connection()
        database_status = "ONLINE"
        database_message = "Database connection active ✓"
    except Exception as e:
        database_message = str(e)
    
    # Check Terminal (Channels)
    terminal_status = "OFFLINE"
    terminal_message = "Channel layer unavailable"
    try:
        channel_layer = get_channel_layer()
        if channel_layer is not None:
            terminal_status = "ONLINE"
            terminal_message = "Channel layer active ✓"
        else:
            terminal_message = "Channel layer is None"
    except Exception as e:
        terminal_message = str(e)
    
    # Check CashApp (Payments)
    payments_status = "OFFLINE"
    payments_message = "CashApp tags not configured"
    try:
        cashtag_primary = getattr(settings, 'CASHTAG_PRIMARY', None)
        cashtag_secondary = getattr(settings, 'CASHTAG_SECONDARY', None)
        
        if cashtag_primary and cashtag_secondary:
            payments_status = "ONLINE"
            payments_message = f"CashApp tags configured: {cashtag_primary}, {cashtag_secondary} ✓"
        else:
            payments_message = "CashApp tags missing from settings"
    except Exception as e:
        payments_message = str(e)
    
    context = {
        'database_status': database_status,
        'database_message': database_message,
        'terminal_status': terminal_status,
        'terminal_message': terminal_message,
        'payments_status': payments_status,
        'payments_message': payments_message,
    }
    
    return render(request, 'admin/support/system_health.html', context)
