#!/usr/bin/env python
import os
import django
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lostfound.settings')
django.setup()

from accounts.models import User
from items.models import Item, Category
from django.utils import timezone

def init_data():
    print("开始初始化数据...")
    
    # 创建管理员用户
    admin_user = None
    try:
        admin_user = User.objects.get(student_id='admin')
        print("管理员用户已存在")
    except User.DoesNotExist:
        admin_user = User.objects.create_superuser(
            student_id='admin',
            phone='13800138000',
            password='admin123',
            nickname='系统管理员'
        )
        print("管理员用户创建成功: admin / admin123")
    
    # 创建普通用户
    users = []
    for i in range(1, 4):
        try:
            user = User.objects.get(student_id=f'202400{i}')
            users.append(user)
            print(f"用户 {f'202400{i}'} 已存在")
        except User.DoesNotExist:
            user = User.objects.create_user(
                student_id=f'202400{i}',
                phone=f'138001380{i}0',
                password='123456',
                nickname=f'学生{i}'
            )
            users.append(user)
            print(f"用户创建成功: {f'202400{i}'} / 123456")
    
    # 创建分类
    categories_data = ['证件类', '电子产品', '衣物配饰', '书籍资料', '钥匙', '其他']
    for cat_name in categories_data:
        Category.objects.get_or_create(name=cat_name)
    print("分类创建完成")
    
    # 生成示例物品数据
    now = timezone.now()
    
    items_data = [
        {
            'title': '黑色钱包',
            'type': Item.TYPE_LOST,
            'item_type': 'other',
            'location': '图书馆二楼',
            'time': now - timedelta(hours=3),
            'description': '黑色皮质钱包，内有身份证和银行卡',
            'contact': '13800138010',
        },
        {
            'title': '苹果AirPods',
            'type': Item.TYPE_FOUND,
            'item_type': 'electronic',
            'location': '食堂门口',
            'time': now - timedelta(hours=5),
            'description': '白色AirPods充电盒，在食堂门口捡到',
            'contact': '13800138020',
        },
        {
            'title': '学生证',
            'type': Item.TYPE_FOUND,
            'item_type': 'card',
            'location': '教学楼A座',
            'time': now - timedelta(days=1),
            'description': '捡到学生证一张，姓名张三，学号2023001',
            'contact': '13800138030',
        },
        {
            'title': '蓝色雨伞',
            'type': Item.TYPE_LOST,
            'item_type': 'other',
            'location': '操场看台下',
            'time': now - timedelta(days=2),
            'description': '蓝色折叠伞，伞面有卡通图案',
            'contact': '13800138010',
        },
        {
            'title': '高等数学教材',
            'type': Item.TYPE_FOUND,
            'item_type': 'book',
            'location': '自习室302',
            'time': now - timedelta(days=3),
            'description': '捡到高等数学教材一本，书内有笔记',
            'contact': '13800138020',
        }
    ]
    
    # 创建物品
    for i, item_data in enumerate(items_data):
        Item.objects.get_or_create(
            title=item_data['title'],
            defaults={
                'type': item_data['type'],
                'item_type': item_data['item_type'],
                'location': item_data['location'],
                'time': item_data['time'],
                'description': item_data['description'],
                'contact': item_data['contact'],
                'author': users[i % len(users)],
                'status': 'pending',
            }
        )
    
    print(f"示例物品创建完成，共 {len(items_data)} 条")
    print("\n初始化完成！")
    print("\n测试账号:")
    print("管理员: admin / admin123")
    print("学生1: 2024001 / 123456")
    print("学生2: 2024002 / 123456")
    print("学生3: 2024003 / 123456")

if __name__ == '__main__':
    init_data()
