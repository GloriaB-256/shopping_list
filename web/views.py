from django.shortcuts import render, redirect
from web.models import Product

# Create your views here.
def homepage(request):
    all_products = Product.objects.all()
    context = {
        'products': all_products
    }
    return render(request, 'home.html', context)

def addpage(request):
    if request.method == 'POST':
        body = request.POST
        s_item = body.get('item')
        s_description = body.get('description')
        s_quantity = body.get('quantity')
        s_unit_px = body.get('unit_px')

        new_product = Product(
            item = s_item,
            description = s_description,
            quantity = s_quantity,
            unit_px = s_unit_px
        )
        new_product.save()
        return redirect('homepage')
    return render(request, 'add.html')

def viewpage(request, product_id):
    selected_product = Product.objects.get(pk=product_id)
    context = {
        'product': selected_product
    }
    return render(request, 'view.html', context)

def deletepage(request, product_id):
    selected_product = Product.objects.get(pk=product_id)
    if request.method == 'POST':
        selected_product.delete()
        return redirect('homepage')

    context = {
        'product': selected_product
    }
    return render(request, 'delete.html', context)

def editpage(request, product_id):
    selected_product = Product.objects.get(pk=product_id)
    if request.method == 'POST':
        body = request.POST
        s_item = body.get('item')
        s_description = body.get('description')
        s_quantity = body.get('quantity')
        s_unit_px = body.get('unit_px')
        selected_product.item = s_item
        selected_product.description = s_description
        selected_product.quantity = s_quantity
        selected_product.unit_px = s_unit_px
        selected_product.save()
        return redirect('homepage')
    
    context = {
        'product': selected_product
    }
    
    return render(request, 'edit.html', context)