from django.urls import path

from . import views

urlpatterns = [path("index.html", views.index, name="index"),
			path("Signup.html", views.Signup, name="Signup"),
			path("SignupAction", views.SignupAction, name="SignupAction"),	    	
			path("UserLogin.html", views.UserLogin, name="UserLogin"),
			path("UserLoginAction", views.UserLoginAction, name="UserLoginAction"),
			path("TextChat.html", views.TextChat, name="TextChat"),
			path("VoiceChat", views.VoiceChat, name="VoiceChat"),	
			path("ChatData", views.ChatData, name="ChatData"),	
			path("record", views.record, name="record"),

			path("TeluguVoiceChat", views.TeluguVoiceChat, name="TeluguVoiceChat"),	
			path("telugurecord", views.telugurecord, name="telugurecord"),
]