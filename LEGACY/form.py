from django import forms

class Matrices(forms.Form):
    choices = [
        ('1x1', '1x1'),
        ('2x1', '1x2'),
        ('2x2', '2x2'),
        ('3x1', '1x3'),
        ('3x2', '2x3'),
        ('3x3', '3x3'),
        ('4x1', '1x4'),
        ('4x2', '2x4'),
        ('4x3', '3x4'),
        ('4x4', '4x4'),
    ]
    order1 = forms.ChoiceField(choices=choices, label='Select Matrix 1 Order')
    order2 = forms.ChoiceField(choices=choices, label='Select Matrix 2 Order')



