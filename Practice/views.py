from django.shortcuts import render

def home(request):
    context = {
        "name" :"Rahul",
        "fruits": [
            "Apple" , "Mango " , "Lichi" , "Gavava" , "Pinapple" 
        
        ],
        "user": "Aman",
        "is_student":"True",
        "marks": 72,

    }

    return render(request,"home.html",context)


# Create your views here.
