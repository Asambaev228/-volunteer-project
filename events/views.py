from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Event, VolunteerApplication, EventCategory

def event_list(request):
    events = Event.objects.filter(status='active').order_by('event_date')
    return render(request, 'events/event_list.html', {'events': events})

@login_required
def event_detail(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    user_application = None
    
    if request.user.is_authenticated:
        user_application = VolunteerApplication.objects.filter(
            volunteer=request.user, 
            event=event
        ).first()
    
    return render(request, 'events/event_detail.html', {
        'event': event,
        'user_application': user_application
    })

@login_required
def apply_for_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    
    # Проверяем нет ли уже заявки
    existing_application = VolunteerApplication.objects.filter(
        volunteer=request.user, 
        event=event
    ).first()
    
    if existing_application:
        messages.warning(request, 'Вы уже подавали заявку на это мероприятие')
    else:
        # Создаем новую заявку
        application = VolunteerApplication.objects.create(
            volunteer=request.user,
            event=event,
            status='pending'
        )
        messages.success(request, 'Заявка успешно подана! Ожидайте подтверждения.')
    
    return redirect('event_detail', event_id=event_id)
def event_search(request):
    query = request.GET.get('q', '')
    category_filter = request.GET.get('category', '')
    date_filter = request.GET.get('date', '')
    
    events = Event.objects.filter(status='active')
    
    # Поиск по названию и описанию
    if query:
        events = events.filter(title__icontains=query) | events.filter(description__icontains=query)
    
    # Фильтрация по категории
    if category_filter:
        events = events.filter(category_id=category_filter)
    
    # Фильтрация по дате (будущие мероприятия)
    if date_filter == 'future':
        from django.utils import timezone
        events = events.filter(event_date__gte=timezone.now())
    elif date_filter == 'past':
        from django.utils import timezone
        events = events.filter(event_date__lt=timezone.now())
    
    categories = EventCategory.objects.all()
    
    return render(request, 'events/event_search.html', {
        'events': events,
        'query': query,
        'categories': categories,
        'selected_category': category_filter,
        'selected_date': date_filter
    })