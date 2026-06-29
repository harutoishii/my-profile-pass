from django.db import models

class Profile(models.Model):
    nickname = models.CharField(max_length=100, verbose_name="ニックネーム")
    favorite_color = models.CharField(max_length=100, verbose_name="好きな色")
    favorite_food = models.CharField(max_length=100, verbose_name="好きな食べ物")
    favorite_animal = models.CharField(max_length=100, verbose_name="好きな動物")
    favorite_place = models.CharField(max_length=100, verbose_name="好きな場所")
    favorite_number = models.IntegerField(verbose_name="ラッキーナンバー")
    hobby = models.CharField(max_length=100, verbose_name="趣味")

    def __str__(self):
        return self.nickname
