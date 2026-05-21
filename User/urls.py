from django.urls import path
from User import views
app_name='User'
urlpatterns = [
     path('homepage/',views.homepage,name="homepage"),
     path('Editprofile/',views.Editprofile,name="Editprofile"),
     path('Myprofile/',views.Myprofile,name="Myprofile"),
     path('Changepassword/',views.Changepassword,name="Changepassword"),
     path('Complaint/',views.Complaint,name="Complaint"),
     path('delcomplaint/<int:did>/',views.delcomplaint,name="delcomplaint"),
     path('editcomplaint/<int:eid>/',views.editcomplaint,name="editcomplaint"),
     path('Feedback/',views.Feedback,name="Feedback"),
     path('delfeedback/<int:did>/',views.delfeedback,name="delfeedback"),
     path('editfeedback/<int:did>/',views.editfeedback,name="editfeedback"),
     path('AddVehicle/',views.AddVehicle,name="AddVehicle"),
     path('AjaxBrand/',views.AjaxBrand,name="AjaxBrand"),
     path('Ajaxmodel/',views.AjaxModel,name="AjaxModel"),
     path('deladdvehicle/<int:did>/',views.deladdvehicle,name="deladdvehicle"),
     path('Gallery/<int:vid>/',views.Gallery,name="Gallery"),
     path('delgallery/<int:did>/<int:vid>/',views.delgallery,name="delgallery"),
     path('ViewRequest/',views.ViewRequest,name="ViewRequest"),
     path('Accept/<int:did>',views.Accept,name="Accept"),
     path('Reject/<int:did>',views.Reject,name="Reject"),
     path('ViewScrapcenter/<int:vid>/',views.ViewScrapcenter,name="ViewScrapcenter"),
     path('Request/<int:vid>/<int:sid>',views.Request,name="Request"),
     path('MyRequest/',views.MyRequest,name="MyRequest")

]

    
