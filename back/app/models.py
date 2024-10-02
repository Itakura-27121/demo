from django.db import models

class Detail(models.Model):
    username = models.CharField('ユーザー名', max_length=100, default='No Name')
    detail_name = models.CharField('明細名称', max_length=50)
    price = models.IntegerField('金額')
    created_at = models.DateTimeField('作成日', auto_now_add=True)
    updated_at = models.DateTimeField('更新日', auto_now=True)
    created_by = models.CharField('作成者', max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 't_details'
        db_table_comment = '明細のテーブル'
        verbose_name = '明細'
        verbose_name_plural = 'Detail'
