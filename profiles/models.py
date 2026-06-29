from django.db import models

class ProfileItem(models.Model):
    label = models.CharField(max_length=100, verbose_name="項目名")
    value = models.CharField(max_length=100, verbose_name="内容")
    order = models.IntegerField(default=0, verbose_name="順番")

    def __str__(self):
        return f"{self.label}：{self.value}"