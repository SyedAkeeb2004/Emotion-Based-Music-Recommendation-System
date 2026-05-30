from django.shortcuts import render
from django.template import RequestContext
from django.contrib import messages
from django.http import HttpResponse
import os
import pymysql
import numpy as np
import pandas as pd
import random
from django.views.decorators.csrf import csrf_exempt
from sklearn.feature_extraction.text import TfidfVectorizer
from numpy import dot
from numpy.linalg import norm
import speech_recognition as sr
import subprocess
from django.core.files.storage import FileSystemStorage
from googletrans import Translator

global uname

dataset1 = pd.read_excel("Dataset/headache.xlsx")
dataset1 = dataset1.iloc[1:len(dataset1)]
dataset2 = pd.read_excel("Dataset/cold.xlsx")
dataset2 = dataset2.iloc[1:len(dataset2)]
dataset3 = pd.read_excel("Dataset/fever.xlsx")
dataset3 = dataset3.iloc[1:len(dataset3)]
dataset4 = pd.read_excel("Dataset/stomach_pain.xlsx")
dataset4 = dataset4.iloc[1:len(dataset4)]
dataset5 = pd.read_excel("Dataset/vomiting.xlsx")
dataset5 = dataset5.iloc[1:len(dataset5)]
print(dataset1.shape)
print(dataset2.shape)
print(dataset3.shape)
print(dataset4.shape)
print(dataset5.shape)

dataset = pd.concat([dataset1, dataset2, dataset3, dataset4, dataset5])
print(dataset.shape)

disease = []
medicine = []
prevention = []
recognizer = sr.Recognizer()
translator = Translator()

X = []
dataset = dataset.values
for i in range(0, len(dataset)):
    age_range = dataset[i, 0].strip().lower()
    bp = dataset[i, 1].strip().lower()
    sugar = dataset[i, 2].strip().lower()
    symptoms = dataset[i, 3].lower()
    disease.append(dataset[i, 4].strip())
    medicine.append(dataset[i, 5].strip())
    prevention.append(dataset[i, 6].strip())
    age_range = age_range.replace("-", " ")
    symptoms = symptoms.replace(",", "")
    ranges = age_range.split(" ")
    start = int(ranges[0].strip())
    end = int(ranges[1].strip()) + 1
    data = ""
    for i in range(start, end):
        data += str(i)+" "
    data = data.strip()+" "+sugar.strip()+" "+bp.strip()+" "+symptoms.strip()
    X.append(data)

vectorizer = TfidfVectorizer(use_idf=True, smooth_idf=False, norm=None, decode_error='replace')
X = vectorizer.fit_transform(X).toarray()
print(X.shape)

dataset1 = pd.read_excel("TeluguData/headache.xlsx")
dataset1 = dataset1.iloc[1:len(dataset1)]
dataset2 = pd.read_excel("TeluguData/cold.xlsx")
dataset2 = dataset2.iloc[1:len(dataset2)]
dataset3 = pd.read_excel("TeluguData/fever.xlsx")
dataset3 = dataset3.iloc[1:len(dataset3)]
dataset4 = pd.read_excel("TeluguData/stomach_pain.xlsx")
dataset4 = dataset4.iloc[1:len(dataset4)]
dataset5 = pd.read_excel("TeluguData/vomitings.xlsx")
dataset5 = dataset5.iloc[1:len(dataset5)]
print(dataset1.shape)
print(dataset2.shape)
print(dataset3.shape)
print(dataset4.shape)
print(dataset5.shape)

telugu_dataset = pd.concat([dataset1, dataset2, dataset3, dataset4, dataset5])

telugu_disease = []
telugu_medicine = []
telugu_prevention = []

telugu_X = []
telugu_dataset = telugu_dataset.values
for i in range(0, len(telugu_dataset)):
    age_range = telugu_dataset[i, 0].strip()
    bp = telugu_dataset[i, 1].strip()
    sugar = telugu_dataset[i, 2].strip()
    symptoms = telugu_dataset[i, 3]
    telugu_disease.append(telugu_dataset[i, 4].strip())
    telugu_medicine.append(telugu_dataset[i, 5].strip())
    telugu_prevention.append(telugu_dataset[i, 6].strip())
    age_range = age_range.replace("-", " ")
    symptoms = symptoms.replace(",", "")
    ranges = age_range.split(" ")
    start = int(ranges[0].strip())
    end = int(ranges[1].strip()) + 1
    data = ""
    for k in range(start, end):
        data += str(k)+" "
    data = data.strip()+" "+sugar.strip()+" "+bp.strip()+" "+symptoms.strip()
    telugu_X.append(data)
telugu_vectorizer = TfidfVectorizer(use_idf=True, smooth_idf=False, norm=None, decode_error='replace')
telugu_X = telugu_vectorizer.fit_transform(telugu_X).toarray() 

symptoms_question = None
age_question = None
bp_question = None
sugar_question = None

@csrf_exempt
def telugurecord(request):
    if request.method == "POST":
        global symptoms_question, age_question, bp_question, sugar_question, telugu_X, telugu_vectorizer, telugu_disease, telugu_medicine, telugu_prevention
        audio_data = request.FILES.get('data')
        fs = FileSystemStorage()
        if os.path.exists('BotApp/static/record.wav'):
            os.remove('BotApp/static/record.wav')
        if os.path.exists('BotApp/static/record1.wav'):
            os.remove('BotApp/static/record1.wav')    
        fs.save('BotApp/static/record.wav', audio_data)
        path = 'E:/vittal/oct24/Chatbot/BotApp/static/'
        res = subprocess.check_output(path+'ffmpeg.exe -i '+path+'record.wav '+path+'record1.wav', shell=True)
        with sr.WavFile('BotApp/static/record1.wav') as source:
            audio = recognizer.record(source)
        try:
            question = recognizer.recognize_google(audio, language='te-IN')
            print(question)
        except Exception as ex:
            question = "unable to recognize"
        reply =  "unable to recognize"
        if question != "unable to recognize":
            if symptoms_question is None:
                symptoms_question = question
                reply = "Recorded "+symptoms_question+"\n"
                reply += "నేను మీ వయస్సు తెలుసుకోవచ్చా?"
            elif age_question is None:
                age_question = question
                reply = "Recorded "+age_question+"\n"
                reply += "నీకు బీపీ ఉందా. 'అవును' లేదా 'లేదు' అని ప్రత్యుత్తరం ఇవ్వండి"
            elif bp_question is None:
                bp_question = question
                reply = "Recorded "+bp_question+"\n"
                reply += "మీకు షుగర్ ఉందా. 'అవును' లేదా 'లేదు' అని ప్రత్యుత్తరం ఇవ్వండి"
            elif sugar_question is None:
                sugar_question = question
            if age_question is not None and sugar_question is not None and bp_question is not None and symptoms_question is not None:
                data = age_question.strip().lower()+" "+sugar_question.strip().lower()+" "+bp_question.strip().lower()+" "+symptoms_question.strip().lower()
                data = telugu_vectorizer.transform([data]).toarray()
                data = data[0]
                max_accuracy = 0
                index = -1
                for i in range(len(telugu_X)):
                    predict_score = dot(telugu_X[i], data) / (norm(telugu_X[i])* norm(data))
                    if predict_score > max_accuracy:
                        max_accuracy = predict_score
                        index = i
                if index != -1:
                    reply = "వ్యాధి అంచనా  = "+telugu_disease[index]+"\n"
                    reply += "మందులు = "+telugu_medicine[index]+"\n"
                    reply += "నివారణ = "+telugu_prevention[index]                
                else:
                    reply = "నా మోడల్‌కి మీ ప్రశ్నల గురించి తెలియదు చూడండి"
                symptoms_question = None
                age_question = None
                bp_question = None
                sugar_question = None
        return HttpResponse("Chatbot: "+reply, content_type="text/plain")


@csrf_exempt
def record(request):
    if request.method == "POST":
        global symptoms_question, age_question, bp_question, sugar_question, X, vectorizer, disease, medicine, prevention
        audio_data = request.FILES.get('data')
        fs = FileSystemStorage()
        if os.path.exists('BotApp/static/record.wav'):
            os.remove('BotApp/static/record.wav')
        if os.path.exists('BotApp/static/record1.wav'):
            os.remove('BotApp/static/record1.wav')    
        fs.save('BotApp/static/record.wav', audio_data)
        path = 'E:/vittal/oct24/Chatbot/BotApp/static/'
        res = subprocess.check_output(path+'ffmpeg.exe -i '+path+'record.wav '+path+'record1.wav', shell=True)
        with sr.WavFile('BotApp/static/record1.wav') as source:
            audio = recognizer.record(source)
        try:
            question = recognizer.recognize_google(audio)
            print(question)
        except Exception as ex:
            question = "unable to recognize"
        reply =  "unable to recognize"
        if question != "unable to recognize":
            if symptoms_question is None:
                symptoms_question = question
                reply = "May i know your Age?"
            elif age_question is None:
                age_question = question
                reply = "Do you have BP. Reply as 'Yes I Have' or 'No I dont have'"
            elif bp_question is None:
                bp_question = question
                reply = "Do you have Sugar. Reply as 'Yes I Have' or 'No I dont have'"
            elif sugar_question is None:
                sugar_question = question
            if age_question is not None and sugar_question is not None and bp_question is not None and symptoms_question is not None:
                data = age_question.strip().lower()+" "+sugar_question.strip().lower()+" "+bp_question.strip().lower()+" "+symptoms_question.strip().lower()
                data = vectorizer.transform([data]).toarray()
                data = data[0]
                max_accuracy = 0
                index = -1
                for i in range(len(X)):
                    predict_score = dot(X[i], data) / (norm(X[i])* norm(data))
                    if predict_score > max_accuracy:
                        max_accuracy = predict_score
                        index = i
                if index != -1 and max_accuracy > 0.45:
                    reply = "Disease Prediction  = "+disease[index]+"\n"
                    reply += "Medicines = "+medicine[index]+"\n"
                    reply += "Prevention = "+prevention[index]                
                else:
                    reply = "Look my model is unaware of your questions"
                symptoms_question = None
                age_question = None
                bp_question = None
                sugar_question = None
        return HttpResponse("Chatbot: "+reply+"\n"+translator.translate(reply, dest='te').text, content_type="text/plain")            

@csrf_exempt
def ChatData(request):
    if request.method == 'GET':
        global symptoms_question, age_question, bp_question, sugar_question, X, vectorizer, disease, medicine, prevention
        question = request.GET.get('mytext', False)
        reply = ""
        if symptoms_question is None:
            symptoms_question = question
            reply = "May i know your Age?"
        elif age_question is None:
            age_question = question
            reply = "Do you have BP. Reply as Yes or No"
        elif bp_question is None:
            bp_question = question
            reply = "Do you have Sugar. Reply as Yes or No"
        elif sugar_question is None:
            sugar_question = question
        if age_question is not None and sugar_question is not None and bp_question is not None and symptoms_question is not None:
            data = age_question.strip().lower()+" "+sugar_question.strip().lower()+" "+bp_question.strip().lower()+" "+symptoms_question.strip().lower()
            data = vectorizer.transform([data]).toarray()
            data = data[0]
            output =  "unable to recognize"
            max_accuracy = 0
            index = -1
            for i in range(len(X)):
                predict_score = dot(X[i], data) / (norm(X[i])* norm(data))
                if predict_score > max_accuracy:
                    max_accuracy = predict_score
                    index = i
            if index != -1 and max_accuracy > 0.45:
                reply = "Disease Prediction  = "+disease[index]+"\n"
                reply += "Medicines = "+medicine[index]+"\n"
                reply += "Prevention = "+prevention[index]                
            else:
                reply = "Look my model is unaware of your questions"
            symptoms_question = None
            age_question = None
            bp_question = None
            sugar_question = None
        data = str(random.randint(200, 1000))
        songs = '<table border="1" align="center"><tr><th>Song File</th><th>Click here to play</th></tr>'
        for i in range(0, 5):
            songs += '<tr><td>'+str(i+1)+'</td><td><a href="index.html" target="blank">Song '+str(i+1)+'</a></td></tr>'
        reply += songs+'</table><br/>'
        return HttpResponse("Chatbot: "+reply, content_type="text/html")

def TextChat(request):
    if request.method == 'GET':
       return render(request, 'TextChat.html', {})

def VoiceChat(request):
    if request.method == 'GET':
       return render(request, 'VoiceChat.html', {})

def TeluguVoiceChat(request):
    if request.method == 'GET':
       return render(request, 'TeluguVoiceChat.html', {})    

def UserLogin(request):
    if request.method == 'GET':
       return render(request, 'UserLogin.html', {})  

def index(request):
    if request.method == 'GET':
       return render(request, 'index.html', {})

def Signup(request):
    if request.method == 'GET':
       return render(request, 'Signup.html', {})

def UserLoginAction(request):
    if request.method == 'POST':
        global uname
        username = request.POST.get('t1', False)
        password = request.POST.get('t2', False)
        page = "UserLogin.html"
        status = "Invalid login"
        con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'Chatbot',charset='utf8')
        with con:
            cur = con.cursor()
            cur.execute("select username,password FROM signup")
            rows = cur.fetchall()
            for row in rows:
                if row[0] == username and password == row[1]:
                    uname = username
                    status = "Welcome "+uname
                    page = "UserScreen.html"
                    break		
        context= {'data': status}
        return render(request, page, context)

def SignupAction(request):
    if request.method == 'POST':
        person = request.POST.get('t1', False)
        password = request.POST.get('t2', False)
        contact = request.POST.get('t3', False)
        email = request.POST.get('t4', False)
        address = request.POST.get('t5', False)
        output = "none"
        con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'Chatbot',charset='utf8')
        with con:
            cur = con.cursor()
            cur.execute("select username FROM signup")
            rows = cur.fetchall()
            for row in rows:
                if row[0] == person:
                    output = email+" Username already exists"
                    break
        if output == 'none':
            db_connection = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'Chatbot',charset='utf8')
            db_cursor = db_connection.cursor()
            student_sql_query = "INSERT INTO signup VALUES('"+person+"','"+password+"','"+contact+"','"+email+"','"+address+"')"
            db_cursor.execute(student_sql_query)
            db_connection.commit()
            print(db_cursor.rowcount, "Record Inserted")
            if db_cursor.rowcount == 1:
                output = 'Signup Process Completed'
        context= {'data':output}
        return render(request, 'Signup.html', context)
      

