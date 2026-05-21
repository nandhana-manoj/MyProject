from django.shortcuts import render,redirect
from Guest.models import *
from User.models import *
from Scrapcenter.models import*

# Create your views here.
def Homepage(request):
    return render(request,'Scrapcenter/Homepage.html')
def Myprofile(request):
    scrapcenterdata=tbl_scrapcenter.objects.get(id=request.session["sid"])
    return render(request,'Scrapcenter/Myprofile.html',{"scrapcenterdata":scrapcenterdata})
def Editprofile(request):
    scrapcenterdata=tbl_scrapcenter.objects.get(id=request.session["uid"])
    if request.method=="POST":
        scrapname=request.POST.get("txt_name")
        scrapemail=request.POST.get("txt_email")
        scrapcontact=request.POST.get("txt_number")
        scrapaddress=request.POST.get("txt_address")
        scrapcenterdata.scrap_name=scrapname
        scrapcenterdata.scrap_email=scrapemail
        scrapcenterdata.scrap_contact=scrapcontact
        scrapcenterdata.scrap_address=scrapaddress
        scrapcenterdata.save()
        return render(request,'Scrapcenter/Editprofile.html',{"msg":"Data Updated"})
    else:
        return render(request,'Scrapcenter/Editprofile.html',{"scrapcenterdata":scrapcenterdata})
def Changepassword(request):
    scrapcenterdata=tbl_scrapcenter.objects.get(id=request.session["sid"])
    if request.method=="POST":
        opassword=request.POST.get("txt_opassword")
        npassword=request.POST.get("txt_npassword")
        cpassword=request.POST.get("txt_cpassword")
        print(scrapcenterdata.scrap_password)
        if opassword==scrapcenterdata.scrap_password:
            if npassword==cpassword:
                scrapcenterdata.scrap_password=cpassword
                scrapcenterdata.save()
                return render(request,'Scrapcenter/Changepassword.html',{"msg":"Password Changed"})
            else:
                return render(request,'Scrapcenter/Changepassword.html',{"msg":"Password mismatched"})
        else:
            return render(request,'Scrapcenter/Changepassword.html',{"msg":"Password Incorrect"})
    return render(request,'Scrapcenter/Changepassword.html',{'scrapcenterdata':scrapcenterdata})
def Complaint(request):
    scrapcenterid=tbl_scrapcenter.objects.get(id=request.session["sid"])
    scrapcenterdata=tbl_complaint.objects.filter(scrapcenterid=scrapcenterid)
    if request.method=="POST":
        title=request.POST.get("txt_title")
        content=request.POST.get("txt_content")
        tbl_complaint.objects.create(complaint_title=title,complaint_content=content,scrapcenterid=scrapcenterid)
        return redirect('Scrapcenter:Complaint')
    else:
        return render(request,'Scrapcenter/Complaint.html', {'scrapcenterdata':scrapcenterdata})
def delcomplaint(request,did):
    tbl_complaint.objects.get(id=did).delete()
    return render(request,'Scrapcenter/Complaint.html',{"msg":"Data Deleted"})   
def editcomplaint(request,eid):
    editdata=tbl_complaint.objects.get(id=eid)
    if request.method=="POST":
        title=request.POST.get("txt_title")
        content=request.POST.get("txt_content")
        editdata.complaint_title=title
        editdata.complaint_content=content
        editdata.save()
        return render(request,'Scrapcenter/Complaint.html',{"msg":"Data Updated"})
    else:
        return render(request,'Scrapcenter/Complaint.html',{'editdata':editdata})
def ViewVehicles(request):
    newuserdata=tbl_newuser.objects.all()
    categorydata=tbl_category.objects.all()
    branddata=tbl_brand.objects.all()
    modeldata=tbl_model.objects.all()
    avdata=tbl_addvehicle.objects.all()
    galdata=tbl_gallery.objects.all()
    return render(request,'Scrapcenter/ViewVehicles.html',{'newuserdata':newuserdata,'categorydata':categorydata,'branddata':branddata,'modeldata':modeldata,'avdata':avdata})
def Request(request,vid):
    requestdata=tbl_request.objects.all()
    vehicleid=tbl_addvehicle.objects.get(id=vid)
    scrapcenterid=tbl_scrapcenter.objects.get(id=request.session["sid"])
    if request.method=="POST":
        amount=request.POST.get("txt_amount")
        remark=request.POST.get("txt_remark")
        tbl_request.objects.create(
            request_amount=amount,
            request_remark=remark,
            scrapcenter=scrapcenterid,
            vehicle=vehicleid
        )
        return render(request,'Scrapcenter/Request.html',{"msg":"Data Inserted",'vid':vid})
    else:
        return render(request,'Scrapcenter/Request.html',{'requestdata':requestdata,'vid':vid})

def MyRequest(request):
    requestdata=tbl_request.objects.filter(scrapcenter=request.session["sid"])
    return render(request,'Scrapcenter/MyRequest.html',{'requestdata':requestdata})    
def ViewRequest(request):
    requestdata=tbl_sendrequest.objects.filter(scrapcenter=request.session["sid"])
    newuserdata=tbl_newuser.objects.all()
    galdata=tbl_gallery.objects.all()
    avdata=tbl_addvehicle.objects.all()
    return render(request,'Scrapcenter/ViewRequest.html',{'requestdata':requestdata,
    'newuserdata':newuserdata,
    'galdata':galdata,
    'avdata':avdata})

def RequestReply(request,rid): 
    data=tbl_sendrequest.objects.get(id=rid)
    if request.method=='POST':
        amount=request.POST.get("txt_amount")
        remark=request.POST.get("txt_remark")
        data.request_amount=amount
        data.request_remark=remark
        data.save()
        return redirect('Scrapcenter:ViewRequest')
    else:
        return render(request,'Scrapcenter/Request.html')