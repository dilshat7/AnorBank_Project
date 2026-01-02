from faker import Faker

fake = Faker()

def get_user_payload():
    """Data generation for profiles or resumes"""
    return {
        "name": fake.name(),
        "job": fake.job(),
        "email": fake.email()
    }
