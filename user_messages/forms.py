from django import forms
from .models import Message
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Field, Submit

class NewMessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ("user_receiver", "subject", "message")
        widgets = {
            "message": forms.Textarea(attrs={
                "rows": 4,
                "placeholder": "Write your message here...",
                "class": "form-control",
            }),
        }

    def __init__(self, *args, **kwargs):
        hide_receiver = kwargs.pop('hide_receiver', False)
        super().__init__(*args, **kwargs)
        if hide_receiver:
            self.fields['user_receiver'].widget = forms.HiddenInput()

        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            Field("user_receiver", "To", placeholder="Select a user"),  
            Field("subject"),
            Field("message", wrapper_class="mb-3"),
            Submit("submit", "Send", css_class="btn btn-primary w-100 d-flex")
        )

class ReplyMessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['subject', 'message']
        widgets = {
            "message": forms.Textarea(attrs={
                "rows": 4,
                "placeholder": "Write your message here...",
                "class": "form-control",
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(

            Field("subject"),
            Field("message", wrapper_class="mb-3"),
            Submit("submit", "Reply", css_class="btn btn-primary w-100 d-flex")
        )
