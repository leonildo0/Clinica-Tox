# 🏥 ClinicaTox — Sistema de Gestão Clínica

Sistema completo para clínica médica especializada em:
- **Exames Toxicológicos** (CTB, admissional, etc.)
- **Exames de Visão** (acuidade visual)
- **Exames Psicotécnicos** (avaliação psicológica)

## 🛠️ Instalação

```bash
# 1. Clone ou extraia o projeto
cd clinica_tox

# 2. Crie e ative o ambiente virtual
python -m venv venv
source venv/bin/activate       # Linux/Mac
venv\Scripts\activate          # Windows

# 3. Execute o setup automático
bash setup.sh
```

## ▶️ Executar

```bash
python manage.py runserver
```

Acesse: http://127.0.0.1:8000  
Usuário: **admin** | Senha: **admin123**

## 📦 Módulos

| Módulo | Funcionalidades |
|--------|----------------|
| **Dashboard** | KPIs, gráficos financeiros, agenda do dia |
| **Pacientes** | Cadastro completo, CNH, histórico de atendimentos |
| **Empresas** | Cadastro com contrato, desconto, funcionários |
| **Médicos** | Cadastro, especialidades, grade de horários |
| **Agendamento** | Agenda por dia, status em tempo real |
| **Exames** | Tipos de exame, resultados, laudos |
| **Financeiro** | Receitas/despesas, relatório com gráficos |

## 🔑 Variáveis de Configuração

Edite `clinica/settings.py` para customizar:
- `CLINICA_NOME`, `CLINICA_TELEFONE`, `CLINICA_EMAIL`
- `TIME_ZONE` (padrão: America/Belem)
- `DATABASES` (troque SQLite por PostgreSQL em produção)
