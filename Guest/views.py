from django.shortcuts import render,redirect
from Administrator.models import *
from Guest.models import *

# Create your views here.
def Newuser(request):
    districtdata=tbl_district.objects.all()
    if request.method=="POST":
        placeid=tbl_place.objects.get(id=request.POST.get("sel_place"))
        username=request.POST.get("txt_name")
        useremail=request.POST.get("txt_email")
        usercontact=request.POST.get("txt_contact")
        userpassword=request.POST.get("txt_password")
        userconfirmpassword=request.POST.get("txt_password")
        useraddress=request.POST.get("txt_address")
        userphoto=request.FILES.get("txt_photo")
        userproof=request.FILES.get("txt_proof")
        usergender=request.POST.get("gender")
        userdob=request.POST.get("txt_number")
        if userpassword==userconfirmpassword:
            tbl_newuser.objects.create(user_name=username, user_email=useremail,user_contact=usercontact,user_password=userpassword,user_photo=userphoto,user_proof=userproof,user_gender=usergender,user_dob=userdob,user_address=useraddress,place=placeid)
            return render(request,'Guest/Newuser.html',{"msg":"Data Inserted"})
        else:
            return render(request,'Guest/Newuser.html',{"msg":"Password mismatched"})

    else:
        return render(request,'Guest/Newuser.html',{'districts':districtdata})
def Ajaxplace(request):
    district=request.GET.get("did")
    placedata=tbl_place.objects.filter(district=district)
    return render(request,'Guest/Ajaxplace.html',{'places':placedata})
def Login(request):
    if request.method=="POST":
        email=request.POST.get("txt_email")
        password=request.POST.get("txt_password")
        usercount=tbl_newuser.objects.filter(user_email=email,user_password=password).count()
        admincount=tbl_admin.objects.filter(admin_email=email,admin_password=password).count()
        appcount=tbl_scrapcenter.objects.filter(scrap_email=email,scrap_password=password).count()
        if usercount>0:
            userdata=tbl_newuser.objects.get(user_email=email,user_password=password)
            request.session["uid"]=userdata.id
            return redirect("User:homepage")
        elif admincount>0:
            admindata=tbl_admin.objects.get(admin_email=email,admin_password=password)
            request.session["aid"]=admindata.id
            request.session["aname"]=admindata.admin_name
            return redirect("Administrator:Homepage")
        elif appcount>0:
            scrapdata=tbl_scrapcenter.objects.get(scrap_email=email,scrap_password=password)
            request.session["sid"]=scrapdata.id
            return redirect("Scrapcenter:Homepage")
        else:
            return render(request,'Guest/Login.html',{"msg":"Invalid email or password"})


    else:       
        return render(request,'Guest/Login.html')
def ScrapcenterRegistration(request):
    scrapcenterdata=tbl_scrapcenter.objects.all()
    districtdata=tbl_district.objects.all()
    if request.method=="POST":
        placeid=tbl_place.objects.get(id=request.POST.get("sel_place"))
        scrapname=request.POST.get("txt_name")
        scrapemail=request.POST.get("txt_email")
        scrapcontact=request.POST.get("txt_number")
        scrappassword=request.POST.get("txt_password")
        scrapaddress=request.POST.get("txt_address")
        scrapphoto=request.FILES.get("txt_photo")
        scrapproof=request.FILES.get("txt_proof")
        tbl_scrapcenter.objects.create(
            scrap_name=scrapname,
            scrap_email=scrapemail,
            scrap_contact=scrapcontact,
            scrap_password=scrappassword,
            scrap_address=scrapaddress,
            scrap_photo=scrapphoto,
            scrap_proof=scrapproof,
            place=placeid)
        return render(request,'Guest/ScrapcenterRegistration.html',{"msg":"Data Inserted"})
    else:
        return render(request,'Guest/Scrapcenterregistration.html',{'scrapcenterdata':scrapcenterdata,'districts':districtdata})
def index(request):
    return render(request,"Guest/index.html")