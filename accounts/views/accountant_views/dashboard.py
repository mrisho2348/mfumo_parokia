from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from accounts.decorators import role_required
from fedha.models import CollectionBatch


@login_required
@role_required(allowed_positions=['ACCOUNTANT'])
def accountant_dashboard(request):
    return render(request, 'accountant_panel/dashboard.html')


@login_required
@role_required(allowed_positions=['ACCOUNTANT'])
def pending_collection_batches(request):
    """Mhasibu pekee ndiye anaweza kuthibitisha makusanyo yaliyowasilishwa."""
    if request.method == 'POST':
        batch = get_object_or_404(CollectionBatch, pk=request.POST.get('batch_id'), status='SUBMITTED')
        decision = request.POST.get('decision')
        if decision == 'approve':
            batch.status, batch.approved_by, batch.approved_at = 'APPROVED', request.user, timezone.now()
            messages.success(request, f'Makusanyo #{batch.pk} yameidhinishwa.')
        elif decision == 'reject':
            batch.status = 'REJECTED'
            messages.warning(request, f'Makusanyo #{batch.pk} yamekataliwa.')
        else:
            messages.error(request, 'Uamuzi batili.')
            return redirect('accountant:collection_approvals')
        batch.save()
        return redirect('accountant:collection_approvals')
    batches = CollectionBatch.objects.filter(status='SUBMITTED').select_related('community', 'created_by').prefetch_related('contributions')
    return render(request, 'accountant_panel/collection_approvals.html', {'batches': batches})
