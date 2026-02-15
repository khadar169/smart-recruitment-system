from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count
from .models import OfferLetter, FakeReport, Company
from .forms import OfferGenerationForm, ReportFraudForm
import uuid

def landing_page(request):
    return render(request, 'core/landing.html')

def generate_offer(request):
    if request.method == 'POST':
        form = OfferGenerationForm(request.POST)
        if form.is_valid():
            offer = form.save(commit=False)
            
            # Simple keyword detection
            suspicious_keywords = ["whatsapp", "telegram", "training fee", "registration fee", "urgent joining", "pay", "money"]
            text_to_check = (offer.company_name + " " + offer.role + " " + offer.salary).lower()
            
            if any(keyword in text_to_check for keyword in suspicious_keywords):
                offer.status = 'Suspicious'
            
            # Check against reported scams
            if FakeReport.objects.filter(company_name__icontains=offer.company_name).exists():
                 offer.status = 'Fake'

            offer.save()
            return redirect('view_offer', unique_id=offer.unique_id)
    else:
        form = OfferGenerationForm()
    return render(request, 'core/generate.html', {'form': form})

def view_offer(request, unique_id):
    offer = get_object_or_404(OfferLetter, unique_id=unique_id)
    return render(request, 'core/view_offer.html', {'offer': offer})

def report_fraud(request):
    if request.method == 'POST':
        form = ReportFraudForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ReportFraudForm()
    return render(request, 'core/report.html', {'form': form})

def dashboard(request):
    total_reports = FakeReport.objects.count()
    verified_offers = OfferLetter.objects.filter(status='Verified').count()
    scam_offers = OfferLetter.objects.filter(status__in=['Fake', 'Suspicious']).count()
    recent_reports = FakeReport.objects.order_by('-created_at')[:5]
    
    context = {
        'total_reports': total_reports,
        'verified_offers': verified_offers,
        'scam_offers': scam_offers,
        'recent_reports': recent_reports,
    }
    return render(request, 'core/dashboard.html', context)

def verify_offer_page(request):
    if request.method == 'POST':
        unique_id = request.POST.get('unique_id')
        try:
            offer = OfferLetter.objects.get(unique_id=unique_id)
            return redirect('view_offer', unique_id=offer.unique_id)
        except (OfferLetter.DoesNotExist, ValueError):
            return render(request, 'core/verify.html', {'error': 'Invalid Offer ID'})
    return render(request, 'core/verify.html')
