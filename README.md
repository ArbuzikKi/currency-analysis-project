# Currency ETL & Analytics Project

Этот проект имитирует работу аналитической платформы в финтехе.

### Стек технологий:
- **DB:** PostgreSQL (deploy в Docker Compose)
- **Language:** Python (Pandas, SQLAlchemy)
- **Analytics:** PostgreSQL Window Functions

### Что внутри:
- Автоматизированный пайплайн загрузки данных в БД.
- Генератор волатильных котировок для тестирования гипотез.
- SQL-скрипт для расчета динамики цен (разницы курсов) с использованием оконных функций.
