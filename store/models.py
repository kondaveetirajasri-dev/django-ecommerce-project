from django.db import models


class Product(models.Model):

    p_id = models.AutoField(primary_key=True)

    p_name = models.CharField(max_length=100)

    p_quantity = models.IntegerField()

    p_price = models.FloatField()

    p_type = models.CharField(max_length=100)

    def __str__(self):

        return self.p_name


class Cart(models.Model):

    cart_id = models.AutoField(primary_key=True)

    product = models.ForeignKey(Product,
                                on_delete=models.CASCADE)

    cart_quantity = models.IntegerField(default=1)

    total_price = models.FloatField()

    def __str__(self):

        return str(self.cart_id)