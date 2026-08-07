from django import forms

class ContactForm(forms.Form):
    nom = forms.CharField(
        max_length=100,
        label="Votre nom",
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Entrez votre nom'})
    )
    email = forms.EmailField(
        label="Votre email",
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Entrez votre email'})
    )
    message = forms.CharField(
        label="Votre message",
        widget=forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Votre message...', 'rows': 5})
    )