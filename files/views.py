import os
from django.shortcuts import render, redirect, get_object_or_404
from django.http import FileResponse, Http404
from django.conf import settings
from django.utils import timezone
from datetime import timedelta
from .models import SharedItem
from .forms import ShareForm, AccessCodeForm


def get_client_ip(request):
    """Get client IP address from request"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


def is_same_network(request, creator_ip):
    """Check if current user is on same network as creator"""
    current_ip = get_client_ip(request)
    # Simple check: compare first 3 octets of IP (local network)
    if creator_ip and current_ip:
        creator_parts = creator_ip.split('.')[:3]
        current_parts = current_ip.split('.')[:3]
        return creator_parts == current_parts
    return False


def home(request):
    """Home page with share form"""
    if request.method == 'POST':
        form = ShareForm(request.POST, request.FILES)
        if form.is_valid():
            share_type = form.cleaned_data['share_type']
            
            # Create shared item
            shared_item = SharedItem(item_type=share_type)
            
            if share_type == 'file' and form.cleaned_data.get('file'):
                shared_item.file = form.cleaned_data['file']
                shared_item.original_filename = form.cleaned_data['file'].name
            elif share_type == 'photo' and form.cleaned_data.get('photo'):
                shared_item.file = form.cleaned_data['photo']
                shared_item.original_filename = form.cleaned_data['photo'].name
            elif share_type == 'url':
                shared_item.url = form.cleaned_data.get('url')
            
            # Store creator's IP for network checking
            shared_item.creator_ip = get_client_ip(request)
            shared_item.save()
            
            return redirect('share_result', code=shared_item.access_code)
    else:
        form = ShareForm()
    
    return render(request, 'home.html', {'form': form})


def share_result(request, code):
    """Show share result with access code"""
    shared_item = get_object_or_404(SharedItem, access_code=code)
    
    # Check if expired
    if shared_item.is_expired():
        shared_item.delete()
        raise Http404("This shared item has expired.")
    
    return render(request, 'share_result.html', {
        'shared_item': shared_item,
        'access_code': code
    })


def verify_code(request):
    """Verify access code for remote users"""
    if request.method == 'POST':
        form = AccessCodeForm(request.POST)
        if form.is_valid():
            code = form.cleaned_data['access_code']
            try:
                shared_item = SharedItem.objects.get(access_code=code)
                
                # Check if expired
                if shared_item.is_expired():
                    shared_item.delete()
                    form.add_error('access_code', 'This code has expired.')
                    return render(request, 'verify_code.html', {'form': form})
                
                # Store verified code in session
                request.session['verified_code'] = code
                return redirect('access_content', code=code)
                
            except SharedItem.DoesNotExist:
                form.add_error('access_code', 'Invalid access code.')
    else:
        form = AccessCodeForm()
    
    return render(request, 'verify_code.html', {'form': form})


def access_content(request, code):
    """Access shared content - direct for same network, code required for remote"""
    shared_item = get_object_or_404(SharedItem, access_code=code)
    
    # Check if expired
    if shared_item.is_expired():
        shared_item.delete()
        raise Http404("This shared item has expired.")
    
    # Check if same network (direct access)
    creator_ip = getattr(shared_item, 'creator_ip', None)
    same_network = is_same_network(request, creator_ip)
    
    # If not same network, check if code is verified in session
    if not same_network:
        verified_code = request.session.get('verified_code')
        if verified_code != code:
            return redirect('verify_code')
    
    return render(request, 'access_content.html', {
        'shared_item': shared_item,
        'same_network': same_network
    })


def download_file(request, code):
    """Download shared file"""
    shared_item = get_object_or_404(SharedItem, access_code=code, item_type__in=['file', 'photo'])
    
    # Check if expired
    if shared_item.is_expired():
        shared_item.delete()
        raise Http404("This shared item has expired.")
    
    # Check access permission
    creator_ip = getattr(shared_item, 'creator_ip', None)
    same_network = is_same_network(request, creator_ip)
    
    if not same_network:
        verified_code = request.session.get('verified_code')
        if verified_code != code:
            return redirect('verify_code')
    
    if shared_item.file:
        file_path = shared_item.file.path
        if os.path.exists(file_path):
            response = FileResponse(open(file_path, 'rb'))
            response['Content-Disposition'] = f'attachment; filename="{shared_item.original_filename}"'
            return response
    
    raise Http404("File not found.")


def local_shares(request):
    """Show all shared items from the same local network (WiFi)"""
    current_ip = get_client_ip(request)
    
    # Get all non-expired items
    all_items = SharedItem.objects.all()
    valid_items = []
    
    for item in all_items:
        if not item.is_expired():
            # Check if same network
            if item.creator_ip and is_same_network(request, item.creator_ip):
                valid_items.append(item)
        else:
            # Clean up expired items
            item.delete()
    
    return render(request, 'local_shares.html', {
        'shared_items': valid_items,
        'current_ip': current_ip,
        'count': len(valid_items)
    })
