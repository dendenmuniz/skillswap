from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Field
from django.forms import Textarea
from .models import UserProfileSkill, Category, Skill, Rating

class AddProfileSkillForm(forms.ModelForm):
    category = forms.ModelChoiceField(queryset=Category.objects.all(), required=False, label="Category")
    skill = forms.ModelChoiceField(queryset=Skill.objects.none(), required=True, label="Skill")

    class Meta:
        model = UserProfileSkill
        fields = ('category', 'skill', 'avaliability', 'description', 'type', 'pitch', 'status')

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        self.fields['status'].widget = forms.Select(choices=[
            (True, 'Active'),
            (False, 'Inactive')
        ])
        self.fields['description'].widget = Textarea(attrs={
            'placeholder': 'Describe the swap',
            'rows': 4,  
        })

        # dynamic skill queryset logic as before
        if self.instance.pk:
            skill = self.instance.skill
            self.fields['category'].initial = skill.category
            if isinstance(self.fields['skill'], forms.ModelChoiceField):
                self.fields['skill'].queryset = Skill.objects.filter(category=skill.category)
        elif 'category' in self.data:
            try:
                category_value = self.data.get('category')
                if category_value is not None:
                    cat_id = int(category_value)
                    if isinstance(self.fields['skill'], forms.ModelChoiceField):
                        self.fields['skill'].queryset = Skill.objects.filter(category_id=cat_id)
                else:
                    if isinstance(self.fields['skill'], forms.ModelChoiceField):
                        self.fields['skill'].queryset = Skill.objects.none()
            except (ValueError, TypeError):
                if isinstance(self.fields['skill'], forms.ModelChoiceField):
                    self.fields['skill'].queryset = Skill.objects.none()
        else:
            if isinstance(self.fields['skill'], forms.ModelChoiceField):
                self.fields['skill'].queryset = Skill.objects.none()

        # Crispy layout for Bootstrap styling + placeholders
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            Field('type', placeholder='Offer or Request'),
            Field('category', placeholder='Select category'),
            Field('skill', placeholder='Select skill'),
            Field('avaliability', placeholder='e.g. Weekends'),
            Field('pitch', placeholder='Your pitch'),
            Field('description', placeholder='Describe the swap'),          
            Field('status', placeholder='e.g. Open'),
            Submit('submit', 'Save', css_class='btn btn-primary mt-3')
        )

class ReviewForm(forms.ModelForm):
    rating = forms.IntegerField(widget=forms.HiddenInput())  # usamos apenas as estrelas no HTML

    class Meta:
        model = Rating
        fields = ( "rating", "comment")
        widgets = {
            "comment": forms.Textarea(attrs={
                "rows": 4,
                "placeholder": "Leave a comment here...",
                "class": "form-control",
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.form_show_labels = False
        self.helper.layout = Layout(
            Field("rating", css_id="rating-input"),  # input hidden
            Field("comment", wrapper_class="mb-3"),
            Submit("submit", "Submit Review", css_class="btn btn-primary w-100")
        )
