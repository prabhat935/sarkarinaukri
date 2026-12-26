"""Django email backend that sends through Brevo's HTTPS API (port 443).

Railway blocks outbound SMTP on Hobby and lower plans, so smtp-relay.brevo.com:587 cannot be used there.
Switched on by setting the BREVO_API_KEY variable (an API key from Brevo > SMTP & API > API Keys)."""
import logging
import os
from email.utils import parseaddr

import requests
from django.core.mail.backends.base import BaseEmailBackend

log = logging.getLogger(__name__)
API_URL = 'https://api.brevo.com/v3/smtp/email'


class BrevoAPIBackend(BaseEmailBackend):
    def send_messages(self, email_messages):
        key = os.environ.get('BREVO_API_KEY', '')
        sent = 0
        for m in email_messages:
            name, addr = parseaddr(m.from_email)
            payload = {
                'sender': {'email': addr, **({'name': name} if name else {})},
                'to': [{'email': r} for r in m.to],
                'subject': m.subject,
                'textContent': m.body,
            }
            try:
                r = requests.post(API_URL, json=payload, timeout=15,
                                  headers={'api-key': key, 'accept': 'application/json'})
                if r.status_code in (200, 201, 202):
                    sent += 1
                else:
                    # status and Brevo's error text only; never the key
                    log.error('Brevo API send failed: %s %s', r.status_code, r.text[:300])
                    if not self.fail_silently:
                        raise RuntimeError('Brevo API error %s' % r.status_code)
            except requests.RequestException as e:
                log.error('Brevo API request failed: %s', type(e).__name__)
                if not self.fail_silently:
                    raise
        return sent
