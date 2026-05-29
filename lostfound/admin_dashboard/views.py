from django.shortcuts import render
from django.contrib.auth.decorators import user_passes_test
from accounts.models import User
from items.models import Item, Category, Claim
from django.db.models import Count

def is_admin(user):
    return user.is_staff

@user_passes_test(is_admin)
def dashboard(request):
    total_users = User.objects.count()
    total_items = Item.objects.count()
    lost_items = Item.objects.filter(type='lost').count()
    found_items = Item.objects.filter(type='found').count()
    completed_items = Item.objects.filter(status='completed').count()
    
    location_stats = Item.objects.values('location').annotate(count=Count('id')).order_by('-count')[:10]
    category_stats = Item.objects.values('item_type').annotate(count=Count('id'))
    
    return render(request, 'admin/dashboard.html', {
        'total_users': total_users,
        'total_items': total_items,
        'lost_items': lost_items,
        'found_items': found_items,
        'completed_items': completed_items,
        'location_stats': location_stats,
        'category_stats': category_stats,
    })

@user_passes_test(is_admin)
def user_management(request):
    users = User.objects.all().order_by('-date_joined')
    return render(request, 'admin/user_management.html', {'users': users})

@user_passes_test(is_admin)
def item_management(request):
    items = Item.objects.all().order_by('-created_at')
    return render(request, 'admin/item_management.html', {'items': items})

@user_passes_test(is_admin)
def category_management(request):
    categories = Category.objects.all()
    if request.method == 'POST':
        name = request.POST.get('name')
        if name:
            Category.objects.create(name=name)
    return render(request, 'admin/category_management.html', {'categories': categories})

@user_passes_test(is_admin)
def delete_category(request, pk):
    category = Category.objects.get(pk=pk)
    category.delete()
    return redirect('category_management')

@user_passes_test(is_admin)
def toggle_user_status(request, pk):
    user = User.objects.get(pk=pk)
    user.is_active = not user.is_active
    user.save()
    return redirect('user_management')

@user_passes_test(is_admin)
def delete_item_admin(request, pk):
    item = Item.objects.get(pk=pk)
    item.delete()
    return redirect('item_management')
