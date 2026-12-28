from decimal import Decimal
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import Workspace, Client, Quote, QuoteItem, Job


class Command(BaseCommand):
    help = 'Seeds realistic Australian tradie demo data'

    def handle(self, *args, **kwargs):
        user, created = User.objects.get_or_create(
            username='tradie_demo',
            defaults={'email': 'demo@aussiesparky.com.au'}
        )
        if created:
            user.set_password('demo1234')
            user.save()

        workspace, _ = Workspace.objects.get_or_create(
            owner=user,
            defaults={
                'business_name': 'Aussie Sparky & Co',
                'abn': '51 824 753 556',
                'gst_rate': Decimal('10.00'),
            }
        )

        clients_data = [
            {'name': 'Liam Henderson', 'email': 'liam@example.com.au', 'phone': '0412 345 678', 'address': '42 Chapel St, Melbourne VIC 3141'},
            {'name': 'Sarah Jenkins', 'email': 'sarah.j@example.com.au', 'phone': '0423 987 654', 'address': '18 Bondi Rd, Sydney NSW 2026'},
            {'name': 'Bayside Property Group', 'email': 'maintenance@bayside.com.au', 'phone': '0434 555 111', 'address': '95 Queen St, Brisbane QLD 4000'},
        ]

        clients = []
        for data in clients_data:
            client, _ = Client.objects.get_or_create(workspace=workspace, name=data['name'], defaults=data)
            clients.append(client)

        quote, q_created = Quote.objects.get_or_create(
            workspace=workspace,
            client=clients[0],
            title='LED Downlight & Switchboard Upgrade',
            defaults={
                'status': 'approved',
                'subtotal': Decimal('455.00'),
                'gst_amount': Decimal('45.50'),
                'total': Decimal('500.50'),
            }
        )

        if q_created:
            QuoteItem.objects.create(quote=quote, description='LED Downlights (Warm White)', item_type='material', quantity=5, unit_price=Decimal('45.00'))
            QuoteItem.objects.create(quote=quote, description='Licensed Electrician Labor', item_type='labor', quantity=2, unit_price=Decimal('115.00'))
            Job.objects.get_or_create(workspace=workspace, quote=quote, defaults={'status': 'scheduled'})

        self.stdout.write(self.style.SUCCESS('Demo data seeded! Login: tradie_demo / demo1234'))