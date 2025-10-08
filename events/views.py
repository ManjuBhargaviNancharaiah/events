from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Event

def list_events(request):
    events = Event.objects.all().order_by('-date')
    return render(request, 'events/list_events.html', {'events': events})

def add_event(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        date = request.POST.get('date')
        location = request.POST.get('location')
        description = request.POST.get('description', '')
        Event.objects.create(name=name, date=date, location=location, description=description)
        messages.success(request, 'Event created successfully.')
        return redirect('list_events')
    return render(request, 'events/add_event.html')

def update_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    if request.method == 'POST':
        event.name = request.POST.get('name')
        event.date = request.POST.get('date')
        event.location = request.POST.get('location')
        event.description = request.POST.get('description', '')
        event.save()
        messages.success(request, 'Event updated successfully.')
        return redirect('list_events')
    return render(request, 'events/update_event.html', {'event': event})

def delete_event(request, event_id):
    
    event = get_object_or_404(Event, id=event_id)
    if request.method == 'POST':
        event.delete()
        messages.success(request, 'Event deleted successfully.')
        return redirect('list_events')
    return render(request, 'events/delete_event.html', {'event': event})
