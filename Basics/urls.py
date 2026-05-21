from django.urls import path
from Basics import views
app_name="Basics"
urlpatterns = [
    path('Sum/',views.Sum,name="Sum"),
    path('Calculator/',views.Calculator,name="Calculator"),
    path('Largestsmallest/',views.LargestSmallest,name="LargestSmallest"),
    path('Student/',views.Student,name="Student")
]