from django import forms
from django.forms import ModelForm
from .models import Airport

class CreateAirportForm(ModelForm):
    class Meta:
        model = Airport
        fields = ['airport_code', 'duration', 'left_node', 'right_node']


class SearchAirportForm(forms.Form):
    airport = forms.ModelChoiceField(queryset=Airport.objects.all())
    direction = forms.ChoiceField(
        choices=[('left', 'Left'), ('right', 'Right')],
        widget=forms.RadioSelect
    )
