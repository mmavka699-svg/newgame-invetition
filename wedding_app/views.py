from django.shortcuts import render, redirect
from django.contrib import messages
from .models import GuestMessage, Guest
from datetime import date

def invitation(request):
    context = {
        'groom_name': 'Abdullah',
        'bride_name': 'Rowida',
        'venue_name': 'Melveta Hall',
        'venue_address': 'Behind the New Parking',
        'event_date': date(2026, 8, 16),
        'event_time': '9:00 PM',
        'dress_code': 'Formal / Elegant',
        'groom_photo': 'groom.jpg',
        'bride_photo': 'bride.jpg',
        'venue_photo': 'venue.jpg',
    }

    # معالجة نموذج الرسالة
    if request.method == 'POST':
        if 'message_submit' in request.POST:
            name = request.POST.get('name')
            message_text = request.POST.get('message')

            if name and message_text:
                GuestMessage.objects.create(name=name, message=message_text)
                messages.success(request, 'Thank you! Your message has been sent ❤️')
                return redirect('wedding_app:invitation')

        # معالجة نموذج تأكيد الحضور
        elif 'rsvp_submit' in request.POST:
            guest_name = request.POST.get('guest_name')
            guest_email = request.POST.get('guest_email')
            guest_phone = request.POST.get('guest_phone')
            is_attending = request.POST.get('is_attending') == 'on'
            plus_one = request.POST.get('plus_one') == 'on'

            if guest_name:
                Guest.objects.create(
                    name=guest_name,
                    email=guest_email,
                    phone=guest_phone,
                    is_attending=is_attending,
                    plus_one=plus_one
                )
                messages.success(request, '✅ Thank you for confirming! We look forward to seeing you 🎉')
                return redirect('wedding_app:invitation')

    # جلب جميع الرسائل مرتبة من الأحدث للأقدم عشان تظهر للناس أول بأول
    all_messages = GuestMessage.objects.all().order_by('-id')
    context['messages_list'] = all_messages

    # جلب عدد الضيوف المؤكدين
    context['guest_count'] = Guest.objects.filter(is_attending=True).count()

    return render(request, 'wedding/invitation.html', context)