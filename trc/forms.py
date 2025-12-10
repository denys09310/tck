from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'dead_line', 'status', 'priority']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['dead_line'].widget = forms.DateTimeInput(attrs={'type': 'datetime-local'})
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})