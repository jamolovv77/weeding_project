from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.utils import timezone
from .models import Guest


WEDDING = {
    'groom': 'Азиз',
    'bride': 'Амина',
    'venue': 'Ресторани Яккасарой',
    'date_text': 'Санаи тӯй',
    'time_text': 'Вақти тӯй',
    'date_iso': '2027-06-15T17:00:00',
}


def register(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        phone = request.POST.get('phone')

        if first_name and last_name and phone:
            guest = Guest.objects.create(
                first_name=first_name,
                last_name=last_name,
                phone=phone
            )

            request.session['guest_id'] = guest.id

            return redirect('invitation')

        messages.error(request, 'Ҳамаи ҷойҳоро пур кунед.')

    return render(request, 'register.html', {
        'wedding': WEDDING
    })


def invitation(request):
    guest_id = request.session.get('guest_id')

    if not guest_id:
        return redirect('register')

    guest = get_object_or_404(Guest, id=guest_id)

    return render(request, 'invitation.html', {
        'guest': guest,
        'wedding': WEDDING
    })


def envelopes(request):
    guest_id = request.session.get('guest_id')

    if not guest_id:
        return redirect('register')

    guest = get_object_or_404(Guest, id=guest_id)

    return render(request, 'envelopes.html', {
        'guest': guest,
        'wedding': WEDDING
    })


def information(request):
    guest_id = request.session.get('guest_id')

    if not guest_id:
        return redirect('register')

    guest = get_object_or_404(Guest, id=guest_id)

    return render(request, 'information.html', {
        'guest': guest,
        'wedding': WEDDING
    })


def response(request):
    guest_id = request.session.get('guest_id')

    if not guest_id:
        return redirect('register')

    guest = get_object_or_404(Guest, id=guest_id)

    if request.method == 'POST':
        answer = request.POST.get('rsvp')

        if answer in ['yes', 'no']:
            guest.rsvp = answer
            guest.responded_at = timezone.now()
            guest.save()

            return redirect('thank_you')

    return render(request, 'response.html', {
        'guest': guest,
        'wedding': WEDDING
    })


def thank_you(request):
    guest_id = request.session.get('guest_id')

    if not guest_id:
        return redirect('register')

    guest = get_object_or_404(Guest, id=guest_id)

    return render(request, 'thank_you.html', {
        'guest': guest,
        'wedding': WEDDING
    })


@staff_member_required
def dashboard(request):
    guests = Guest.objects.all()

    return render(request, 'dashboard.html', {
        'guests': guests,
        'total': guests.count(),
        'yes_count': guests.filter(rsvp='yes').count(),
        'no_count': guests.filter(rsvp='no').count(),
        'waiting_count': guests.filter(rsvp='waiting').count(),
    })