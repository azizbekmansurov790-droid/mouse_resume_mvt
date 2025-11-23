from .models import Contact, Comment,Subscribe
from django.forms import ModelForm

class ContactForm(ModelForm):
    class Meta:
        model = Contact
        fields = ['full_name', 'email', 'subject', 'message']

class CommentForm(ModelForm):
    class Meta:
        model = Comment
        exclude = ['blog']
        fields = ["full_name", "email", 'comment']

class SubscribeForm(ModelForm):
    class Meta:
        model = Subscribe
        fields = ['email']

