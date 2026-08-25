import csv
from faker import Faker
from pathlib import Path

SAVE_PATH = Path(__file__).parent.parent / 'data'

def generate_participants(number=5):
    fake = Faker()
    participants = []
    for _ in range(number):
        name = fake.name()
        username = fake.slug(name)
        domain = fake.free_email_domain()
        email = f"{username}@{domain}"
        gift_ideas = generate_wishlist()
        participants.append({"full_name" : name, "email" : email, "gift_ideas" : gift_ideas})
    return participants

def generate_wishlist(number=3):
    fake = Faker()
    gift_ideas = [
        lambda: f"{fake.color_name().capitalize()} warm sweater",
        lambda: f"{fake.color_name().capitalize()} scarf",
        lambda: f"{fake.color_name().capitalize()} hat",
        lambda: f"{fake.color_name().capitalize()} gloves",
        lambda: f"{fake.color_name().capitalize()} socks",
        lambda: f"Game about {fake.job()}",
        lambda: f"Cup with logo of {fake.company()}",
        lambda: f"Book about {fake.bs()}",
        lambda: f"Gift card for {fake.company()}",
        lambda: f"Headphones with {fake.color_name()} color"
    ]
    chosen_generators = fake.random_elements(elements=gift_ideas, length=number, unique=True)
    
    ideas_list = [gen() for gen in chosen_generators]
    
    return ", ".join(ideas_list)
    
def save_to_csv(participants, filename='participants.csv'):
    SAVE_PATH.mkdir(parents=True, exist_ok=True)
    file_path = SAVE_PATH / filename
    with open(file_path, mode='w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['full_name', 'email', 'gift_ideas']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(participants)

if __name__ == "__main__":
    participants = generate_participants(10)
    save_to_csv(participants)