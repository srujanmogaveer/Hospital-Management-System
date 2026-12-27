from django.contrib.auth.models import User
try:
    u = User.objects.get(username='admin12')
    print(f"User found: {u.username}")
    print(f"Is active: {u.is_active}")
    print(f"Is staff: {u.is_staff}")
    print(f"Is superuser: {u.is_superuser}")
    print(f"Groups: {[g.name for g in u.groups.all()]}")
    if u.check_password('admin12'):
        print("Password 'admin12' is CORRECT")
    else:
        print("Password 'admin12' is INCORRECT")
except User.DoesNotExist:
    print("User 'admin12' NOT FOUND")
