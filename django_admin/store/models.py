
from django.db import models


class Product(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    description = models.TextField(null=True, blank=True)
    price = models.FloatField()
    stock = models.IntegerField(default=0)

    class Meta:
        managed = False
        db_table = "products"

    def __str__(self):
        return self.name


class StoreUser(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    email = models.EmailField()
    password = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = "users"

    def __str__(self):
        return self.email


class Order(models.Model):
    id = models.AutoField(primary_key=True)
    user = models.ForeignKey(
        StoreUser,
        db_column="user_id",
        on_delete=models.DO_NOTHING,
        db_constraint=False,
    )
    total_amount = models.FloatField()
    status = models.CharField(max_length=100)
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = "orders"

    def __str__(self):
        return f"Order #{self.id}"


class OrderItem(models.Model):
    id = models.AutoField(primary_key=True)
    order = models.ForeignKey(
        Order,
        db_column="order_id",
        on_delete=models.DO_NOTHING,
        db_constraint=False,
        related_name="items",
    )
    product = models.ForeignKey(
        Product,
        db_column="product_id",
        on_delete=models.DO_NOTHING,
        db_constraint=False,
    )
    quantity = models.IntegerField()
    price = models.FloatField()

    class Meta:
        managed = False
        db_table = "order_items"

    def __str__(self):
        return f"Order item #{self.id}"
