from django import forms 
from .models import Tasks

class TasksForm(forms.ModelForm):
    
    class Meta:
        model = Tasks
        fields = "__all__"

        widgets = {
            'due_date' : forms.DateInput(attrs={'type' : 'date'}),
            'description' : forms.Textarea(attrs={'rows':4})
        }


