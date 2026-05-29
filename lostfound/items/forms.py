from django import forms
from .models import Item, Claim, Comment, ITEM_TYPES

class ItemForm(forms.ModelForm):
    image1 = forms.ImageField(required=False, label='图片1')
    image2 = forms.ImageField(required=False, label='图片2')
    image3 = forms.ImageField(required=False, label='图片3')

    class Meta:
        model = Item
        fields = ['title', 'item_type', 'location', 'time', 'description', 'contact', 'hide_contact']
        widgets = {
            'time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'description': forms.Textarea(attrs={'rows': 4}),
        }

class ClaimForm(forms.ModelForm):
    class Meta:
        model = Claim
        fields = ['description']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 3, 'placeholder': '请输入留言内容...'}),
        }

class SearchForm(forms.Form):
    keyword = forms.CharField(required=False, label='关键词')
    item_type = forms.ChoiceField(choices=[('', '全部类型')] + list(ITEM_TYPES), required=False, label='物品类型')
    category = forms.CharField(required=False, label='分类')
    start_time = forms.DateField(required=False, label='开始日期', widget=forms.DateInput(attrs={'type': 'date'}))
    end_time = forms.DateField(required=False, label='结束日期', widget=forms.DateInput(attrs={'type': 'date'}))
    type = forms.ChoiceField(choices=[('', '全部'), ('lost', '失物'), ('found', '招领')], required=False, label='类型')
