import pandas as pd
from sqlalchemy import create_engine
from datetime import datetime, timedelta
import random

def run():
    try:
        # Имитируем данные, как будто получили их из API
        rates = []
        base_rates = {'USD': 91.5, 'EUR': 98.2, 'CNY': 12.6}
        
        # Создаем данные за последние 10 "минут", чтобы было на чем строить аналитику
        for i in range(10):
            current_time = datetime.now() - timedelta(minutes=i)
            for code, base_price in base_rates.items():
                # Добавляем случайное колебание цены
                random_rate = base_price + random.uniform(-0.5, 0.5)
                rates.append({
                    'currency': code,
                    'rate': round(random_rate, 4),
                    'date': current_time
                })

        df = pd.DataFrame(rates)
        
        # Подключаемся к базе в Docker
        engine = create_engine('postgresql://user:password@localhost:5432/currency_db')
        
        # Записываем
        df.to_sql('currency_rates', engine, if_exists='replace', index=False)
        print(f"База заполнена тестовыми данными ({len(df)} строк)")

    except Exception as e:
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    run()

