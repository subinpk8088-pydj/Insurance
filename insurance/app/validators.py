import re
from django.core.exceptions import ValidationError
from django.utils.translation import gettext as _

class CustomPasswordValidator:
    def validate(self, password, user=None):
        errors = []
        
        if len(password) < 8:
            errors.append(
                _("This password must contain at least 8 characters.")
            )
        
        if not re.search(r'[A-Z]', password):
            errors.append(
                _("This password must contain at least one uppercase letter.")
            )
        
        if not re.search(r'[!@#?.,/]', password):
            errors.append(
                _("This password must contain at least one special character: @, ., ?, /, #")
            )
        
        if errors:
            raise ValidationError(errors, code='password_validation_error')

    def get_help_text(self):
        return _(
            "Your password must contain at least 8 characters, one uppercase letter, "
            "and one special character: @, ., ?, /, #."
        )