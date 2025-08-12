from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model

User = get_user_model()

class CustomUserCreationForm(UserCreationForm):
  email = forms.EmailField(required=True, 
          widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}))
  cpf = forms.CharField(max_length=11, required=True, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'CPF'}))
  first_name = forms.CharField(max_length=30, required=True)
  last_name = forms.CharField(max_length=30, required=True)
  class Meta:
    model = User
    fields = ('username', 'email', 'cpf', 'first_name', 'last_name', 'password1', 'password2')

  def __init__(self, *args, **kwargs):
    super().__init__(*args, **kwargs)
    self.fields['username'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Nome de usuário'})
    self.fields['password1'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Senha'})
    self.fields['password2'].widget.attrs.update({'class': 'form-control', 'placeholder': "Confirme a senha"})

  def clean_cpf(self):
    cpf = self.cleaned_data.get('cpf')
    if cpf:
      cpf = "".join(filter(str.isdigit, cpf))
      if len(cpf) != 11:
        raise forms.ValidationError("CPF inválido")
    return cpf

  def save(self, commit=True):
    user = super().save(commit=False)
    user.first_name = self.cleaned_data['first_name']
    user.last_name = self.cleaned_data['last_name']
    user.email = self.cleaned_data['email']
    user.cpf = self.clean_cpf()
    if commit:
      user.save()
    return user
    