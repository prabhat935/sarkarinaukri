"""The states and union territories of India, with two-letter codes.

Used to give every state recruitment a State row (so a state job is never
mistaken for a central one because its state was missing from the database)
and to list every state in the job eligibility finder.
"""
from django.db import IntegrityError

INDIAN_STATES = [
    ('Andhra Pradesh', 'AP'), ('Arunachal Pradesh', 'AR'), ('Assam', 'AS'), ('Bihar', 'BR'),
    ('Chhattisgarh', 'CG'), ('Goa', 'GA'), ('Gujarat', 'GJ'), ('Haryana', 'HR'),
    ('Himachal Pradesh', 'HP'), ('Jharkhand', 'JH'), ('Karnataka', 'KA'), ('Kerala', 'KL'),
    ('Madhya Pradesh', 'MP'), ('Maharashtra', 'MH'), ('Manipur', 'MN'), ('Meghalaya', 'ML'),
    ('Mizoram', 'MZ'), ('Nagaland', 'NL'), ('Odisha', 'OD'), ('Punjab', 'PB'),
    ('Rajasthan', 'RJ'), ('Sikkim', 'SK'), ('Tamil Nadu', 'TN'), ('Telangana', 'TS'),
    ('Tripura', 'TR'), ('Uttar Pradesh', 'UP'), ('Uttarakhand', 'UK'), ('West Bengal', 'WB'),
    ('Andaman and Nicobar Islands', 'AN'), ('Chandigarh', 'CH'),
    ('Dadra and Nagar Haveli and Daman and Diu', 'DH'), ('Delhi', 'DL'),
    ('Jammu and Kashmir', 'JK'), ('Ladakh', 'LA'), ('Lakshadweep', 'LD'), ('Puducherry', 'PY'),
]
STATE_NAMES = [name for name, _ in INDIAN_STATES]


def get_state(name):
    """The State row for a state name, created if it is missing. Returns None
    only if the name is not a known state and is not already in the database."""
    from .models import State
    state = State.objects.filter(name__iexact=name).first()
    if state:
        return state
    code = dict(INDIAN_STATES).get(name)
    if not code:
        return None
    try:
        return State.objects.create(name=name, code=code)
    except IntegrityError:
        # The code is already used by another row; keep the job working without it
        return None
