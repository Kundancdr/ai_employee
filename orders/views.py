from django.shortcuts import render, get_object_or_404
from .models import Order, RefundRequest


def orders_list(request):
    orders = Order.objects.filter(user=request.user)
    context = {
        'orders': orders
    }
    return render(request, 'orders_list.html', context)

def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    
    # Get the refund request if it exists
    refunds = RefundRequest.objects.filter(order=order)
    context = {
        'order': order,
        'refunds': refunds
    }
     

    return render(request, 'order_detail.html', context)
