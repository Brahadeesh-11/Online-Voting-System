import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'online_voting_system.settings')
django.setup()

from django.contrib.auth.models import User
from voting_app.models import Candidate

candidates = [
    ('Alice Johnson', 'Party A'),
    ('Bob Smith', 'Party B'),
    ('Charlie Brown', 'Party C'),
]

for name, party in candidates:
    Candidate.objects.get_or_create(name=name, party=party)
print('✅ Candidates added successfully!')

if not User.objects.filter(username='testuser').exists():
    User.objects.create_user(username='testuser', password='test123')
    print('✅ Test user created: testuser / test123')
else:
    print('ℹ️ Test user already exists.')

print('🎉 Seeding complete!')
