from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import get_user_model
from django import forms
from django.core.exceptions import ValidationError
from apps.users.models import Review, ReviewReply, Shop

User = get_user_model()


class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

    def clean_username(self):
        username = self.cleaned_data["username"].strip()

        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError(
                "A user with this username already exists."
            )

        return username

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "A user with this email address already exists."
            )

        return email


class CustomAuthenticationForm(AuthenticationForm):
    class Meta:
        model = User
        fields = ("username", "password")


class EmailVerificationForm(forms.Form):
    code = forms.CharField(min_length=6, max_length=6,
        error_messages={
            "required": "Empty your verification code.",
        }
    )

    def clean_code(self):
        code = self.cleaned_data["code"]
        if not code.isdigit():
            raise ValidationError("The code must contain only digits.")
        if len(code) != 6:
            raise ValidationError("Enter the correct confirmation code.")
        else:
            return code

    def __str__(self):
        return self.code


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ("rating", "comment")
        widgets = {
            "comment": forms.Textarea(attrs={
                "rows": 4,
                "placeholder": "Share your experience with this shop...",
                "class": "w-full rounded-xl border border-gray-300 px-4 py-3 text-sm focus:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-500",
            }),
            "rating": forms.Select(
                choices=[
                    (1, "1 star"),
                    (2, "2 stars"),
                    (3, "3 stars"),
                    (4, "4 stars"),
                    (5, "5 stars"),
                ],
                attrs={
                    "class": "w-full rounded-xl border border-gray-300 px-4 py-3 text-sm focus:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-500",
                },
            )
        }


class ReviewReplyForm(forms.ModelForm):
    class Meta:
        model = ReviewReply
        fields = ("text",)
        widgets = {
            "text": forms.Textarea(attrs={
                "rows": 3,
                "placeholder": "Write your reply...",
                "max_length": 2000,
            }),
        }
        labels = {
            "text": "Your reply",
        }
        error_messages = {
            "text": {
                "required": "Reply text cannot be empty.",
            },
        }


class StaffUserCreationForm(CustomUserCreationForm):
    class Meta:
        model = User
        fields = CustomUserCreationForm.Meta.fields + (
            "first_name", "last_name", "patronymic",
            "document_in_passport", "nn_in_passport", "shop",
        )


class ShopForm(forms.ModelForm):
    class Meta:
        model = Shop
        fields = ("title", "poster", "description")
