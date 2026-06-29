from django.db import models

class SavedPassphrase(models.Model):
    site_name = models.CharField(max_length=100, verbose_name="サイト名")
    passphrase = models.CharField(max_length=200, verbose_name="パスフレーズ")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="作成日時")

    def __str__(self):
        return self.site_name