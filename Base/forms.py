from django import forms

class EmailForm(forms.Form):
    email=forms.EmailField(label="Enter your Email")

class OTPForm(forms.Form):
    email=forms.EmailField(label="Email")
    otp= forms.CharField(label="Enter Your OTP",max_length=6)