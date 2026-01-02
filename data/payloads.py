from faker import Faker

fake = Faker()

def get_user_payload():
    """Генерация данных для профиля или резюме"""
    return {
        "name": fake.name(),
        "job": fake.job(),
        "email": fake.email()
    }
