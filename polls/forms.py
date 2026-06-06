from django import forms
from .models import Task, Category, Tag


class TaskForm(forms.ModelForm):

    class Meta:
        model = Task
        fields = [
            'title',
            'description',
            'category',
            'tags'
        ]


class CategoryForm(forms.ModelForm):

    class Meta:
        model = Category
        fields = ['name']


class TagForm(forms.ModelForm):

    class Meta:
        model = Tag
        fields = ['name']