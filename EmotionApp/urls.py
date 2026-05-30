from django.urls import path

from . import views

urlpatterns = [path("index.html", views.index, name="index"),
               path("TextChatbot.html", views.TextChatbot, name="TextChatbot"),	      
               path("VideoChatbot.html", views.VideoChatbot, name="VideoChatbot"),
               path("VoiceChatbot.html", views.VoiceChatbot, name="VoiceChatbot"),	
	       path("TextChatData", views.TextChatData, name="TextChatData"),	
	       path("PlaySong", views.PlaySong, name="PlaySong"),	
	       path("StopSound", views.StopSound, name="StopSound"),	
	       path("record", views.record, name="record"),	
	       path("WebCam", views.WebCam, name="WebCam"),	
	       path("DetectEmotion", views.DetectEmotion, name="DetectEmotion"),
]
