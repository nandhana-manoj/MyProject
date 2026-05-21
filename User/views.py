from django.shortcuts import render,redirect
from Guest.models import*
from User.models import*
from Scrapcenter.models import*

#ml import
import os
import pandas as pd
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
import joblib

MODEL_PATH = os.path.join("Assets", "Model", "vehicle_weight_model.pkl")
loaded_pipeline = joblib.load(MODEL_PATH)

def Priceprediction(request):
    brandadata=tbl_brand.objects.all()
    typedata=tbl_type.objects.all()
    if 'uid' in request.session:
        if request.method=='POST':
            brand=request.POST.get('SelectBrand')
            brand=tbl_brand.objects.get(id=brand)
            brand=brand.brand_name

            typed=request.POST.get('SelectType')
            typed=tbl_type.objects.get(id=typed)
            typed=typed.type_name

            model=request.POST.get('SelectModel')
            model=tbl_vehiclemodels.objects.get(id=model)
            model=model.model_name

            fuel=request.POST.get('SelectFuelType')

            sample = pd.DataFrame([{
                "vehicle_type": typed,
                "brand": brand,
                "vehicle_name": model,
                "fuel_type": fuel
            }])
            predicted_weight = loaded_pipeline.predict(sample)
            weight = round(float(predicted_weight[0]), 2)
            price=weight*30
            return render(request, 'User/Priceprediction.html',{'bname':brand,'mname':model,'predicted_weight':weight,'price':price,'brand':brandadata,'type':typedata})
        else:
            return render(request, 'User/Priceprediction.html',{'brand':brandadata,'type':typedata})
    else:
        return redirect("Guest:Login")

def homepage(request):
    return render(request,'User/homepage.html')
def Editprofile(request):
    userdata=tbl_newuser.objects.get(id=request.session["uid"])
    if request.method=="POST":
        name=request.POST.get("txt_name")
        email=request.POST.get("txt_email")
        contact=request.POST.get("txt_number")
        address=request.POST.get("txt_address")
        userdata.user_name=name
        userdata.user_email=email
        userdata.user_contact=contact
        userdata.user_address=address
        userdata.save()
        return render(request,'User/Editprofile.html',{"msg":"Data Updated"})
    else:
        return render(request,'User/Editprofile.html',{"userdata":userdata})
def Myprofile(request):
    userdata=tbl_newuser.objects.get(id=request.session["uid"])
    return render(request,'User/Myprofile.html',{"userdata":userdata})
def Changepassword(request):
    userdata=tbl_newuser.objects.get(id=request.session["uid"])
    if request.method=="POST":
        opassword=request.POST.get("txt_opassword")
        npassword=request.POST.get("txt_npassword")
        cpassword=request.POST.get("txt_cpassword")
        if opassword==userdata.user_password and npassword==cpassword:
            userdata.user_password=cpassword
            userdata.save()
            return render(request,'User/Changepassword.html',{"msg":"Password Changed"})
        else:
            return render(request,'User/Changepassword.html',{"msg":"Invalid Password"})
       
    return render(request,'User/Changepassword.html',{'userdata':userdata}) 
def Complaint(request):
    userid=tbl_newuser.objects.get(id=request.session["uid"])
    userdata=tbl_complaint.objects.filter(userid=userid)
    if request.method=="POST":
        title=request.POST.get("txt_title")
        content=request.POST.get("txt_content")
        tbl_complaint.objects.create(complaint_title=title,complaint_content=content,userid=userid)
        return redirect('User:Complaint')
    else:
        return render(request,'User/Complaint.html', {'userdata':userdata})
def delcomplaint(request,did):
    tbl_complaint.objects.get(id=did).delete()
    return render(request,'User/Complaint.html',{"msg":"Data Deleted"})   
def editcomplaint(request,eid):
    editdata=tbl_complaint.objects.get(id=eid)
    if request.method=="POST":
        title=request.POST.get("txt_title")
        content=request.POST.get("txt_content")
        editdata.complaint_title=title
        editdata.complaint_content=content
        editdata.save()
        return render(request,'User/Complaint.html',{"msg":"Data Updated"})
    else:
        return render(request,'User/Complaint.html',{'editdata':editdata})
def Feedback(request):
    fbdata=tbl_feedback.objects.all()
    userid=tbl_newuser.objects.get(id=request.session["uid"])
    if request.method=="POST":
        content=request.POST.get("txt_feedback")
        tbl_feedback.objects.create( fb_content=content,user=userid)
        return render(request,'User/Feedback.html',{"msg":"Data inserted"})
    else:
        return render(request,'User/Feedback.html',{'fbdata':fbdata})
def delfeedback(request,did):
    tbl_feedback.objects.get(id=did).delete()
    return render(request,'User/Feedback.html',{"msg":"Data deleted"})
def editfeedback(request,did):
    editdata=tbl_feedback.objects.get(id=did)
    if request.method=="POST":
        content=request.POST.get("txt_feedback")
        editdata.fb_content=content
        editdata.save()
        return render(request,'User/Feedback.html',{"msg":"Data updated"})
    else:
        return render(request,'User/Feedback.html',{'editdata':editdata})  
def AddVehicle(request):
    avdata=tbl_addvehicle.objects.all()
    category=tbl_category.objects.all()
    newuserid=tbl_newuser.objects.get(id=request.session['uid'])
    branddata=tbl_brand.objects.all()
    modeldata=tbl_model.objects.all()
    if request.method=="POST":
        transmission=request.POST.get("scl_transmission")
        mileage=int(request.POST.get("txt_mileage"))
        fueltype=request.POST.get("scl_fueltype")
        year=request.POST.get("year")
        condition=request.POST.get("scl_condition")
        rcavailability=request.POST.get("availability")
        insurance=request.POST.get("insurance")
        description=request.POST.get("txt_description")
        modelid=tbl_model.objects.get(id=request.POST.get("model"))
        tbl_addvehicle.objects.create(
            transmission_type=transmission,
            vehicle_mileage=mileage,
            fuel_type=fueltype,
            vehicle_condition=condition,
            is_rc_available=rcavailability,
            insurance_status=insurance,
            vehicle_description=description,
            newuser=newuserid,
            model=modelid,
            manufacture_yr=year      
        )
        return render(request,'User/AddVehicle.html',{"msg":"Data Inserted"})
    else:
        return render(request,'User/AddVehicle.html',{'category':category,'avdata':avdata})
def AjaxBrand(request):
    category=request.GET.get("did")
    branddata=tbl_brand.objects.filter(category=category)
    return render(request,'User/AjaxBrand.html',{'brand':branddata})    
def AjaxModel(request):
    brand=request.GET.get("did")
    modeldata=tbl_model.objects.filter(brand=brand)
    return render(request,'User/AjaxModel.html',{'modeldata':modeldata})    
def deladdvehicle(request,did):
    tbl_addvehicle.objects.get(id=did).delete()
    return render(request,'User/AddVehicle.html',{"msg":"Data Deleted"})
def Gallery(request,vid):
    vehicleid=tbl_addvehicle.objects.get(id=vid)
    galdata=tbl_gallery.objects.all()
    if request.method=="POST":
        image=request.FILES.get("txt_image")
        tbl_gallery.objects.create(
            gallery_file=image,
            vehicle=vehicleid
        )
        
        return render(request,'User/Gallery.html',{"msg":"Data Inserted",'vid':vid})
    else:
        return render(request,'User/Gallery.html',{'galdata':galdata,'vid':vid})
def delgallery(request,vid,did):
    tbl_gallery.objects.get(id=did).delete()
    return render(request,'User/Gallery.html',{"msg":"Data Deleted",'vid':vid})

    
def Accept(request,did):
    data=tbl_request.objects.get(id=did)
    data.request_status=1
    data.save()
    return redirect("User:ViewRequest")
def Reject(request,did):
    data=tbl_request.objects.get(id=did)
    data.request_status=2
    data.save()
    return redirect("User:ViewRequest")
def ViewScrapcenter(request,vid):
    scrapcenterdata=tbl_scrapcenter.objects.filter(scrap_status=1)
    return render(request,'User/ViewScrapcenter.html',{'scrapcenterdata':scrapcenterdata,'vid':vid})

def Request(request,vid,sid):
    requestdata=tbl_sendrequest.objects.filter(vehicle__newuser=request.session['uid'])
    addvehicleid=tbl_addvehicle.objects.get(id=vid)
    scrapcenterid=tbl_scrapcenter.objects.get(id=sid)
    tbl_sendrequest.objects.create(
        scrapcenter=scrapcenterid,
        vehicle=addvehicleid
    )
    return redirect("User:MyRequest")
def MyRequest(request):
    requestdata=tbl_sendrequest.objects.filter(vehicle__newuser=request.session['uid'])
    scrapcenterdata=tbl_scrapcenter.objects.all()
    galdata=tbl_gallery.objects.all()
    avdata=tbl_addvehicle.objects.all()
    return render(request,'User/MyRequest.html',{'requestdata':requestdata,
    'scrapcenterdata':scrapcenterdata,
    'galdata':galdata,
    'avdata':avdata})
def ViewRequest(request):
    requestdata=tbl_request.objects.filter(vehicle__newuser=request.session['uid'])
    return render(request,'User/ViewRequest.html',{'requestdata':requestdata})  
    
