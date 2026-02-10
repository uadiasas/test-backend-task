from django.core.management.base import BaseCommand
from core.models import Action, Permission, Resource, Role, User, UserRole


class Command(BaseCommand):
    help = 'Seed initial access control data and demo users.'

    def handle(self, *args, **options):
        actions = {}
        for name in ['read', 'write', 'delete', 'manage']:
            actions[name], _ = Action.objects.get_or_create(name=name)

        resources = {}
        for name in ['documents', 'reports', 'access_control']:
            resources[name], _ = Resource.objects.get_or_create(name=name)

        admin_role, _ = Role.objects.get_or_create(name='admin', defaults={'description': 'Full access'})
        reader_role, _ = Role.objects.get_or_create(name='reader', defaults={'description': 'Read-only access'})
        editor_role, _ = Role.objects.get_or_create(name='editor', defaults={'description': 'Read/write access'})

        Permission.objects.get_or_create(role=admin_role, resource=resources['access_control'], action=actions['manage'])
        for resource in ['documents', 'reports']:
            for action in ['read', 'write', 'delete']:
                Permission.objects.get_or_create(role=admin_role, resource=resources[resource], action=actions[action])

        Permission.objects.get_or_create(role=reader_role, resource=resources['documents'], action=actions['read'])
        Permission.objects.get_or_create(role=reader_role, resource=resources['reports'], action=actions['read'])

        Permission.objects.get_or_create(role=editor_role, resource=resources['documents'], action=actions['read'])
        Permission.objects.get_or_create(role=editor_role, resource=resources['documents'], action=actions['write'])

        admin_user, _ = User.objects.get_or_create(
            email='admin@example.com',
            defaults={'first_name': 'Admin', 'last_name': 'User', 'patronymic': '', 'is_active': True},
        )
        if not admin_user.check_password('Admin123!'):
            admin_user.set_password('Admin123!')
            admin_user.save(update_fields=['password'])

        demo_user, _ = User.objects.get_or_create(
            email='user@example.com',
            defaults={'first_name': 'Regular', 'last_name': 'User', 'patronymic': '', 'is_active': True},
        )
        if not demo_user.check_password('User123!'):
            demo_user.set_password('User123!')
            demo_user.save(update_fields=['password'])

        UserRole.objects.get_or_create(user=admin_user, role=admin_role)
        UserRole.objects.get_or_create(user=demo_user, role=reader_role)

        self.stdout.write(self.style.SUCCESS('Seed data created.'))
