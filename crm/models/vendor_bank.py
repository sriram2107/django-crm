from django.db import models
from .vendor import Vendor

class VendorBankDetails(models.Model):
    vendor = models.ForeignKey(
        Vendor,
        on_delete=models.CASCADE,
        related_name='bank_accounts'
    )

    account_holder_name = models.CharField(max_length=255)
    bank_name = models.CharField(max_length=255)
    branch_name = models.CharField(max_length=255)

    account_number = models.CharField(max_length=50)
    ifsc_code = models.CharField(max_length=20)

    cancelled_cheque = models.FileField(upload_to='vendor/cheques/', null=True, blank=True)

    is_primary = models.BooleanField(default=False)
    is_verified = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.bank_name} - {self.account_number[-4:]}"
