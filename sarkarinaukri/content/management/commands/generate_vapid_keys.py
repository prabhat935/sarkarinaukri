"""Prints a VAPID key pair for browser push. Put the two values in Railway variables
VAPID_PUBLIC_KEY and VAPID_PRIVATE_KEY. Keep the private one secret."""
import base64
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import ec
from django.core.management.base import BaseCommand


def b64(b):
    return base64.urlsafe_b64encode(b).rstrip(b'=').decode()


class Command(BaseCommand):
    help = 'Generate a VAPID key pair'

    def handle(self, *a, **o):
        k = ec.generate_private_key(ec.SECP256R1())
        priv = k.private_numbers().private_value.to_bytes(32, 'big')
        pub = k.public_key().public_bytes(serialization.Encoding.X962, serialization.PublicFormat.UncompressedPoint)
        self.stdout.write('VAPID_PUBLIC_KEY=' + b64(pub))
        self.stdout.write('VAPID_PRIVATE_KEY=' + b64(priv))
