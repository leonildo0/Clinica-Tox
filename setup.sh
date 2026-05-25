#!/bin/bash
echo "📦 Instalando dependências..."
pip install -r requirements.txt
echo "🗄️  Criando banco de dados..."
python manage.py makemigrations
python manage.py migrate
echo "👤 Criando superusuário admin/admin123..."
python manage.py shell -c "
from django.contrib.auth.models import User
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin','admin@clinicatox.com','admin123')
    print('Superusuário criado: admin / admin123')
"
echo "🌱 Carregando dados iniciais..."
python manage.py loaddata initial_data.json 2>/dev/null || true
echo "✅ Pronto! Rode: python manage.py runserver"
