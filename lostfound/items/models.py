from django.db import models
from django.conf import settings
from django.utils import timezone

ITEM_TYPES = [
    ('phone', '手机'),
    ('card', '证件'),
    ('key', '钥匙'),
    ('electronic', '电子产品'),
    ('clothing', '衣物'),
    ('bag', '箱包'),
    ('book', '书籍'),
    ('other', '其他'),
]

STATUS_CHOICES = [
    ('pending', '待处理'),
    ('found', '已找回/已归还'),
    ('completed', '已完成'),
]

class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)
    icon = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.name

class Item(models.Model):
    TYPE_LOST = 'lost'
    TYPE_FOUND = 'found'
    TYPE_CHOICES = [
        (TYPE_LOST, '失物'),
        (TYPE_FOUND, '招领'),
    ]

    title = models.CharField(max_length=100, verbose_name='物品名称')
    item_type = models.CharField(max_length=20, choices=ITEM_TYPES, default='other', verbose_name='物品类型')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='分类')
    location = models.CharField(max_length=200, verbose_name='地点')
    time = models.DateTimeField(verbose_name='时间')
    description = models.TextField(verbose_name='描述')
    contact = models.CharField(max_length=100, blank=True, verbose_name='联系方式')
    hide_contact = models.BooleanField(default=False, verbose_name='隐藏联系方式')
    image1 = models.CharField(max_length=200, blank=True, verbose_name='图片1')
    image2 = models.CharField(max_length=200, blank=True, verbose_name='图片2')
    image3 = models.CharField(max_length=200, blank=True, verbose_name='图片3')
    
    def get_images(self):
        return [img for img in [self.image1, self.image2, self.image3] if img]
    type = models.CharField(max_length=10, choices=TYPE_CHOICES, verbose_name='类型')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name='状态')
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='items')
    views = models.IntegerField(default=0, verbose_name='浏览次数')
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def get_status_display(self):
        if self.type == self.TYPE_LOST:
            status_map = {'pending': '寻找中', 'found': '已找回', 'completed': '已完成'}
        else:
            status_map = {'pending': '待认领', 'found': '已归还', 'completed': '已完成'}
        return status_map.get(self.status, self.status)

class Claim(models.Model):
    STATUS_PENDING = 'pending'
    STATUS_APPROVED = 'approved'
    STATUS_REJECTED = 'rejected'
    STATUS_CHOICES = [
        (STATUS_PENDING, '待审核'),
        (STATUS_APPROVED, '已同意'),
        (STATUS_REJECTED, '已拒绝'),
    ]

    item = models.ForeignKey(Item, on_delete=models.CASCADE, related_name='claims')
    claimant = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='claims')
    description = models.TextField(verbose_name='认领说明')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.claimant} 认领 {self.item}'

class Comment(models.Model):
    item = models.ForeignKey(Item, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='comments')
    content = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f'{self.author} 评论 {self.item}'
