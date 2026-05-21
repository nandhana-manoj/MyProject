from django.urls import path
from Scrapcenter import views
app_name="Scrapcenter"
urlpatterns = [
    path('Homepage/',views.Homepage,name="Homepage"),
    path('Myprofile/',views.Myprofile,name="Myprofile"),
    path('Editprofile/',views.Editprofile,name="Editprofile"),
    path('Changepassword/',views.Changepassword,name="Changepassword"),
    path('Complaint/',views.Complaint,name="Complaint"),
    path('delcomplaint/<int:did>/',views.delcomplaint,name="delcomplaint"),
    path('editcomplaint/<int:eid>/',views.editcomplaint,name="editcomplaint"),
    path('ViewVehicles/',views.ViewVehicles,name="ViewVehicles"),
    path('Request/<int:vid>/',views.Request,name="Request"),
    path('MyRequest/',views.MyRequest,name="MyRequest"),
    path('ViewRequest/',views.ViewRequest,name="ViewRequest"),
    path('RequestReply/<int:rid>/',views.RequestReply,name="RequestReply"),
]