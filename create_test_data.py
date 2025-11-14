import os
import django
from django.utils import timezone
from datetime import timedelta

# Настраиваем Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'volunteer_app.settings')
django.setup()

from django.contrib.auth.models import User
from events.models import EventCategory, Event, VolunteerApplication

def create_test_data():
    print("Создание тестовых данных...")
    
    # Создаем пользователей
    admin_user, created = User.objects.get_or_create(
        username='admin',
        defaults={'email': 'admin@example.com', 'is_staff': True, 'is_superuser': True}
    )
    if created:
        admin_user.set_password('admin123')
        admin_user.save()
    
    guest_user, created = User.objects.get_or_create(
        username='guest',
        defaults={'email': 'guest@example.com'}
    )
    if created:
        guest_user.set_password('guest123')
        guest_user.save()
    
    volunteer_user, created = User.objects.get_or_create(
        username='volunteer',
        defaults={'email': 'volunteer@example.com'}
    )
    if created:
        volunteer_user.set_password('volunteer123')
        volunteer_user.save()
    
    # Создаем категории мероприятий
    categories = [
        ('Экология', 'Мероприятия по защите окружающей среды'),
        ('Социальная помощь', 'Помощь нуждающимся'),
        ('Образование', 'Образовательные мероприятия'),
        ('Культура', 'Культурные события'),
    ]
    
    for name, description in categories:
        category, created = EventCategory.objects.get_or_create(
            name=name,
            defaults={'description': description}
        )
    
    # Создаем мероприятия
    events_data = [
        {
            'title': 'Уборка городского парка',
            'description': 'Ежегодная уборка центрального городского парка. Приглашаем всех желающих помочь сделать наш город чище!',
            'category': EventCategory.objects.get(name='Экология'),
            'organizer': admin_user,
            'event_date': timezone.now() + timedelta(days=7),
            'location': 'Центральный городской парк',
            'required_volunteers': 20,
            'status': 'active'
        },
        {
            'title': 'Помощь пожилым людям',
            'description': 'Развозка продуктов и лекарств пожилым людям, которые не могут выйти из дома.',
            'category': EventCategory.objects.get(name='Социальная помощь'),
            'organizer': admin_user,
            'event_date': timezone.now() + timedelta(days=3),
            'location': 'Центр города',
            'required_volunteers': 15,
            'status': 'active'
        },
        {
            'title': 'Мастер-класс по программированию для детей',
            'description': 'Бесплатный мастер-класс по основам программирования для детей от 10 до 14 лет.',
            'category': EventCategory.objects.get(name='Образование'),
            'organizer': admin_user,
            'event_date': timezone.now() + timedelta(days=14),
            'location': 'Городская библиотека',
            'required_volunteers': 8,
            'status': 'active'
        },
        {
            'title': 'Организация благотворительного концерта',
            'description': 'Помощь в организации и проведении благотворительного концерта для детского дома.',
            'category': EventCategory.objects.get(name='Культура'),
            'organizer': admin_user,
            'event_date': timezone.now() + timedelta(days=21),
            'location': 'Городской концертный зал',
            'required_volunteers': 12,
            'status': 'draft'
        },
    ]
    
    for event_data in events_data:
        event, created = Event.objects.get_or_create(
            title=event_data['title'],
            defaults=event_data
        )
    
    # Создаем заявки волонтеров
    active_events = Event.objects.filter(status='active')
    for event in active_events:
        application, created = VolunteerApplication.objects.get_or_create(
            volunteer=volunteer_user,
            event=event,
            defaults={'status': 'approved'}
        )
    
    print("Тестовые данные созданы успешно!")
    print("\nДоступные аккаунты:")
    print("Админ: admin / admin123")
    print("Волонтер: volunteer / volunteer123") 
    print("Гость: guest / guest123")

if __name__ == '__main__':
    create_test_data()