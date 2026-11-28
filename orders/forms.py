from django import forms
from django.conf import settings
import re

class CreateOrderForm(forms.Form):

    first_name = forms.CharField()
    last_name = forms.CharField()
    phone_number = forms.CharField()

    requires_delivery = forms.ChoiceField(
        choices=[
            ("0", False),
            ("1", True),
        ],
    )


    delivery_address = forms.CharField(required=False)

    payment_on_get = forms.ChoiceField(
        choices=[
            ("0", 'False'),
            ("1", 'True'),
        ],
    )

    TEST_CARD_PAYMENT = "2"
    TEST_CARD_NUMBER = "4242424242424242"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.test_card_enabled = settings.DEBUG and settings.ENABLE_TEST_CARD_CHECKOUT
        if self.test_card_enabled:
            payment = self.fields["payment_on_get"]
            payment.choices = [*payment.choices, (self.TEST_CARD_PAYMENT, "Test card")]
            self.fields["test_card"] = forms.ChoiceField(
                choices=[("", "Select a test card"), (self.TEST_CARD_NUMBER, "4242 4242 4242 4242")],
                required=False,
            )
            self.fields["test_otp"] = forms.CharField(
                required=False,
                strip=False,
                max_length=4,
                widget=forms.PasswordInput(attrs={"inputmode": "numeric"}),
                error_messages={"max_length": "Incorrect test OTP."},
            )

    def clean_phone_number(self):
        data = self.cleaned_data['phone_number']

        if not data.isdigit():
            raise forms.ValidationError("Phone number must contain digits only")

        pattern = re.compile(r'^\d{10}$')
        if not pattern.match(data):
            raise forms.ValidationError("Invalid phone number format")

        return data

    def clean(self):
        cleaned_data = super().clean()

        if cleaned_data.get('requires_delivery') == "1" and not cleaned_data.get('delivery_address'):
            self.add_error('delivery_address', 'Please provide a delivery address')

        if cleaned_data.get("payment_on_get") == self.TEST_CARD_PAYMENT:
            if "test_card" not in self.errors and cleaned_data.get("test_card") != self.TEST_CARD_NUMBER:
                self.add_error("test_card", "Select the test card number.")
            if "test_otp" not in self.errors and cleaned_data.get("test_otp") != "1010":
                self.add_error("test_otp", "Incorrect test OTP.")

        return cleaned_data