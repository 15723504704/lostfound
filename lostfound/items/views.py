import os
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.conf import settings
from .models import Item, Claim, Comment, Category
from .forms import ItemForm, ClaimForm, CommentForm, SearchForm
from messages_app.models import Message

def index(request):
    items = Item.objects.all().order_by('-created_at')
    search_form = SearchForm(request.GET)
    
    if search_form.is_valid():
        keyword = search_form.cleaned_data.get('keyword')
        item_type = search_form.cleaned_data.get('item_type')
        category = search_form.cleaned_data.get('category')
        start_time = search_form.cleaned_data.get('start_time')
        end_time = search_form.cleaned_data.get('end_time')
        type_filter = search_form.cleaned_data.get('type')
        
        if keyword:
            items = items.filter(title__icontains=keyword) | items.filter(description__icontains=keyword) | items.filter(location__icontains=keyword)
        if item_type:
            items = items.filter(item_type=item_type)
        if category:
            items = items.filter(category__name=category)
        if start_time:
            items = items.filter(time__gte=start_time)
        if end_time:
            items = items.filter(time__lte=end_time)
        if type_filter:
            items = items.filter(type=type_filter)
    
    paginator = Paginator(items, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    categories = Category.objects.all()
    return render(request, 'items/index.html', {
        'page_obj': page_obj,
        'search_form': search_form,
        'categories': categories,
    })

def item_detail(request, pk):
    item = get_object_or_404(Item, pk=pk)
    item.views += 1
    item.save()
    
    comments = Comment.objects.filter(item=item).order_by('created_at')
    claim_form = ClaimForm()
    comment_form = CommentForm()
    
    user_claim = None
    if request.user.is_authenticated:
        user_claim = Claim.objects.filter(item=item, claimant=request.user).first()
    
    can_claim = request.user.is_authenticated and item.type == Item.TYPE_LOST and item.status == 'pending' and not user_claim
    
    return render(request, 'items/detail.html', {
        'item': item,
        'comments': comments,
        'claim_form': claim_form,
        'comment_form': comment_form,
        'user_claim': user_claim,
        'can_claim': can_claim,
    })

@login_required
def publish_lost(request):
    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES)
        if form.is_valid():
            item = form.save(commit=False)
            item.type = Item.TYPE_LOST
            item.author = request.user
            
            for i in range(1, 4):
                image = request.FILES.get(f'image{i}')
                if image:
                    filename = f'{item.created_at.strftime("%Y%m%d%H%M%S")}_{i}.jpg'
                    filepath = os.path.join(settings.MEDIA_ROOT, 'items', filename)
                    os.makedirs(os.path.dirname(filepath), exist_ok=True)
                    with open(filepath, 'wb') as f:
                        for chunk in image.chunks():
                            f.write(chunk)
                    setattr(item, f'image{i}', f'items/{filename}')
            item.save()
            return redirect('index')
    else:
        form = ItemForm()
    return render(request, 'items/publish.html', {'form': form, 'type': 'lost'})

@login_required
def publish_found(request):
    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES)
        if form.is_valid():
            item = form.save(commit=False)
            item.type = Item.TYPE_FOUND
            item.author = request.user
            
            for i in range(1, 4):
                image = request.FILES.get(f'image{i}')
                if image:
                    filename = f'{item.created_at.strftime("%Y%m%d%H%M%S")}_{i}.jpg'
                    filepath = os.path.join(settings.MEDIA_ROOT, 'items', filename)
                    os.makedirs(os.path.dirname(filepath), exist_ok=True)
                    with open(filepath, 'wb') as f:
                        for chunk in image.chunks():
                            f.write(chunk)
                    setattr(item, f'image{i}', f'items/{filename}')
            item.save()
            
            Message.objects.create(
                sender=request.user,
                receiver=request.user,
                title='招领信息发布成功',
                content=f'您发布的招领信息「{item.title}」已成功发布，请等待失主认领。'
            )
            
            return redirect('index')
    else:
        form = ItemForm()
    return render(request, 'items/publish.html', {'form': form, 'type': 'found'})

@login_required
def edit_item(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.user != item.author and not request.user.is_staff:
        return redirect('index')
    
    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            item = form.save(commit=False)
            for i in range(1, 4):
                image = request.FILES.get(f'image{i}')
                if image:
                    filename = f'{item.updated_at.strftime("%Y%m%d%H%M%S")}_{i}.jpg'
                    filepath = os.path.join(settings.MEDIA_ROOT, 'items', filename)
                    os.makedirs(os.path.dirname(filepath), exist_ok=True)
                    with open(filepath, 'wb') as f:
                        for chunk in image.chunks():
                            f.write(chunk)
                    setattr(item, f'image{i}', f'items/{filename}')
            item.save()
            return redirect('item_detail', pk=pk)
    else:
        form = ItemForm(instance=item)
    return render(request, 'items/edit.html', {'form': form, 'item': item})

@login_required
def delete_item(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.user == item.author or request.user.is_staff:
        item.delete()
    return redirect('index')

@login_required
def claim_item(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.method == 'POST':
        form = ClaimForm(request.POST)
        if form.is_valid():
            claim = form.save(commit=False)
            claim.item = item
            claim.claimant = request.user
            claim.save()
            
            Message.objects.create(
                sender=request.user,
                receiver=item.author,
                title='新的认领申请',
                content=f'用户「{request.user.nickname}」申请认领您发布的失物「{item.title}」，请前往「我的发布」查看详情并审核。'
            )
            
            return redirect('item_detail', pk=pk)
    return redirect('item_detail', pk=pk)

@login_required
def approve_claim(request, pk):
    claim = get_object_or_404(Claim, pk=pk)
    if request.user == claim.item.author or request.user.is_staff:
        claim.status = Claim.STATUS_APPROVED
        claim.save()
        
        Message.objects.create(
            sender=request.user,
            receiver=claim.claimant,
            title='认领申请已通过',
            content=f'您对「{claim.item.title}」的认领申请已被同意，请联系发布者{claim.item.author.nickname}完成交接。'
        )
        
        claim.item.status = 'found'
        claim.item.save()
        
    return redirect('my_publish')

@login_required
def reject_claim(request, pk):
    claim = get_object_or_404(Claim, pk=pk)
    if request.user == claim.item.author or request.user.is_staff:
        claim.status = Claim.STATUS_REJECTED
        claim.save()
        
        Message.objects.create(
            sender=request.user,
            receiver=claim.claimant,
            title='认领申请已拒绝',
            content=f'您对「{claim.item.title}」的认领申请未通过审核，请确认物品信息后再次尝试。'
        )
        
    return redirect('my_publish')

@login_required
def complete_item(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.user == item.author or request.user.is_staff:
        item.status = 'completed'
        item.save()
    return redirect('item_detail', pk=pk)

@login_required
def add_comment(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.item = item
            comment.author = request.user
            comment.save()
            
            if request.user != item.author:
                Message.objects.create(
                    sender=request.user,
                    receiver=item.author,
                    title='新的留言',
                    content=f'用户「{request.user.nickname}」在您发布的「{item.title}」下留言，请前往查看。'
                )
                
    return redirect('item_detail', pk=pk)

@login_required
def my_publish(request):
    items = Item.objects.filter(author=request.user).order_by('-created_at')
    return render(request, 'items/my_publish.html', {'items': items})

@login_required
def my_claims(request):
    claims = Claim.objects.filter(claimant=request.user).order_by('-created_at')
    return render(request, 'items/my_claims.html', {'claims': claims})
