from django.shortcuts import render,redirect
from Administrator.models import *
from Guest.models import *
from User.models import *


def District(request):
    districtdata=tbl_district.objects.all()
    if request.method=="POST":
      districtname=request.POST.get("txt_district")
      tbl_district.objects.create(
        district_name=districtname)
      return render(request,'Administrator/District.html',{"msg":"Data Inserted.."})
    else:  
        return render(request,'Administrator/District.html',{'districtdata':districtdata})
def  deldistrict(request,did):
    tbl_district.objects.get(id=did).delete()
   # return redirect('Administrator:District')
    return render(request,'Administrator/District.html',{"msg":"Data Deleted"})
def editdistrict(request,eid):
    editdata=tbl_district.objects.get(id=eid)
    if request.method=="POST":
        name=request.POST.get("txt_district")
        editdata.district_name=name
        editdata.save()
        return render(request,'Administrator/District.html',{"msg":"Data Updated"})
    else:
        return render(request,'Administrator/District.html',{'editdata':editdata})
            
def AdminRegistration(request):
    admindata=tbl_admin.objects.all()
    if request.method=="POST":
      adminname=request.POST.get("txt_name")
      adminemail=request.POST.get("txt_email")
      admincontact=request.POST.get("txt_contact")
      adminpassword=request.POST.get("txt_password")
      tbl_admin.objects.create(
        admin_name=adminname,
        admin_email=adminemail,
        admin_contact=admincontact,
        admin_password=adminpassword
        )
      return render(request,'Administrator/AdminRegistration.html',{"msg":"Data Inserted"})
    else:
        return render(request,'Administrator/AdminRegistration.html',{'admindata':admindata})
def deladmin(request,did):
        tbl_admin.objects.get(id=did).delete()
        #return redirect('Administrator:admin')
        return render(request,'Administrator/AdminRegistration.html',{"msg":"Data deleted"})
def editadmin(request,eid):
    editdata=tbl_admin.objects.get(id=eid)
    if request.method=="POST":
        name=request.POST.get("txt_name")
        contact=request.POST.get("txt_contact")
        email=request.POST.get("txt_email")
        password=request.POST.get("txt_password")
        editdata.admin_name=name
        editdata.admin_contact=contact
        editdata.admin_email=email
        editdata.admin_password=password
        editdata.save()
        return render(request,'Administrator/AdminRegistration.html',{"msg":"Data Updated"})
    else:
        return render(request,'Administrator/AdminRegistration.html',{'editdata':editdata})
            

def Category(request):
    categorydata=tbl_category.objects.all()
    if request.method=="POST":
      categoryname=request.POST.get("txt_category")
      tbl_category.objects.create(
        category_name=categoryname)
      return render(request,'Administrator/Category.html',{"msg":"Data Inserted"})
    else:
        return render(request,'Administrator/Category.html',{'categorydata':categorydata}) 
def  delcategory(request,did):
    tbl_category.objects.get(id=did).delete()
   # return redirect('Administrator:category')
    return render(request,'Administrator/Category.html',{"msg":"Data Deleted"})
def editcategory(request,eid):
    editdata=tbl_category.objects.get(id=eid)
    if request.method=="POST":
        name=request.POST.get("txt_category")
        editdata.category_name=name
        editdata.save()
        return render(request,'Administrator/Category.html',{"msg":"Data Updated"})
    else:
        return render(request,'Administrator/Category.html',{'editdata':editdata})
def Place(request):
    placedata=tbl_place.objects.all()
    districtdata=tbl_district.objects.all()
    if request.method=="POST":
        placename=request.POST.get("txt_name")
        districtid=tbl_district.objects.get(id=request.POST.get("scl_districtname"))
        pin=request.POST.get("txt_pin")
        tbl_place.objects.create(place_name=placename,district=districtid,place_pin=pin)
        return render(request,'Administrator/Place.html',{"msg":"Data Inserted"})
    else:
        return render(request,'Administrator/Place.html',{'districts':districtdata,'places':placedata})
def delplace(request,did):
    tbl_place.objects.get(id=did).delete()
    #return redirect(request,'Administrator:Place')
    return render(request,'Administrator/Place.html',{"msg":"Data Deleted"})
def editplace(request,eid):
    placedata=tbl_place.objects.get(id=eid)
    districtdata=tbl_district.objects.all()
    if request.method=="POST":
        name=request.POST.get("txt_name")
        districtid=tbl_district.objects.get(id=request.POST.get("scl_districtname"))
        pin=request.POST.get("txt_pin")
        placedata.place_name=name
        placedata.place_pin =pin
        placedata.district=districtid
        placedata.save()
        return render(request,'Administrator/Place.html',{"msg":"Data Updated"})
    else:
        return render(request,'Administrator/Place.html',{'districts':districtdata,'place':placedata})
            


def Product(request):
    return render(request,'Administrator/product.html')
def Brand(request):
    admin=request.session["aname"]
    branddata=tbl_brand.objects.all()
    categorydata=tbl_category.objects.all()
    if request.method=="POST":
        categoryid=tbl_category.objects.get(id=request.POST.get("Category"))
        brandname=request.POST.get("txt_brand")
        tbl_brand.objects.create(brand_name=brandname,category=categoryid)
        return render(request,'Administrator/Brand.html',{"msg":"Data inserted"})
    else:
        return render(request,'Administrator/Brand.html',{'branddata':branddata,'categorydata':categorydata,'name':admin})   
def  delbrand(request,did):
    tbl_brand.objects.get(id=did).delete()
   # return redirect('Administrator:brand')
    return render(request,'Administrator/Brand.html',{"msg":"Data Deleted"})
def editbrand(request,eid):
    editdata=tbl_brand.objects.get(id=eid)
    categorydata=tbl_category.objects.all()
    if request.method=="POST":
        name=request.POST.get("txt_brand")
        editdata.brand_name=name
        editdata.save()
        return render(request,'Administrator/Brand.html',{"msg":"Data Updated"})
    else:
        return render(request,'Administrator/Brand.html',{'editdata':editdata,'categorydata':categorydata})     
                   
def Type(request):
    typedata=tbl_type.objects.all()
    if request.method=="POST":
        typename=request.POST.get("txt_type")
        tbl_type.objects.create(type_name=typename)
        return render(request,'Administrator/Type.html',{"msg":"Data Inserted"})
    else:
        return render(request,'Administrator/Type.html',{'typedata':typedata})
def  deltype(request,did):
    tbl_type.objects.get(id=did).delete()
    return render(request,'Administrator/Type.html',{"msg":"Data Deleted"})
def edittype(request,eid):
    editdata=tbl_type.objects.get(id=eid)
    if request.method=="POST":
        name=request.POST.get("txt_type")
        editdata.type_name=name
        editdata.save()
        return render(request,'Administrator/Type.html',{"msg":"Data Updated"})
    else:
        return render(request,'Administrator/Type.html',{'editdata':editdata})     
                   
def Subcategory(request):
    subcategorydata=tbl_subcategory.objects.all()
    categorydata=tbl_category.objects.all()
    if request.method=="POST":
        subcategoryname=request.POST.get("txt_name")
        categoryid=tbl_category.objects.get(id=request.POST.get("scl_categoryname"))
        tbl_subcategory.objects.create(subcategory_name=subcategoryname,category=categoryid)
        return render(request,'Administrator/Subcategory.html',{"msg":"Data Inserted"})
    else:
        return render(request,'Administrator/Subcategory.html',{'category':categorydata,'subcategory':subcategorydata})

def delsubcategory(request,did):
    tbl_subcategory.objects.get(id=did).delete()
    # return redirect(request,'Administrator/Subcategory.html')
    return render(request,'Administrator/Subcategory.html',{"msg":"Data Deleted"})
def editsubcategory(request,eid):
    subcategorydata=tbl_subcategory.objects.get(id=eid)
    categorydata=tbl_category.objects.all()
    if request.method=="POST":
        subcategoryname=request.POST.get("txt_name")
        categoryid=tbl_category.objects.get(id=request.POST.get("scl_categoryname"))
        subcategorydata.subcategory_name=subcategoryname
        subcategorydata.category=categoryid
        subcategorydata.save()
        return render(request,'Administrator/Subcategory.html',{"msg":"Data Updated"})
    else:
        return render(request,'Administrator/Subcategory.html',{'category':categorydata,'editsubcategory':subcategorydata})
def UserList(request):
    newuserdata=tbl_newuser.objects.all()
    return render(request,'Administrator/UserList.html',{'newuserdata':newuserdata})

def Homepage(request):
    admin=request.session["aname"]
    return render(request,'Administrator/Homepage.html',{'name':admin})    
def ViewComplaint(request):
    vcdata=tbl_complaint.objects.filter(userid__isnull=False)
    scrapcenterdata=tbl_complaint.objects.filter(scrapcenterid__isnull=False)
    return render(request,'Administrator/ViewComplaint.html',{'vcdata':vcdata,'scrapcenterdata':scrapcenterdata})
def Reply(request,did):
    complaintdata=tbl_complaint.objects.get(id=did)
    if request.method=="POST":
        reply_data=request.POST.get("txt_reply")
        complaintdata.complaint_reply=reply_data
        complaintdata.complaint_status=1
        complaintdata.save()
        return redirect('Administrator:ViewComplaint')
    else:
        return render(request,'Administrator/Reply.html')
def ViewFeedback(request):
    vfdata=tbl_feedback.objects.all()
    return render(request,'Administrator/ViewFeedback.html',{'vfdata':vfdata})  
def ScrapcenterList(request):
    scrapcenterdata=tbl_scrapcenter.objects.all()
    return render(request,'Administrator/ScrapcenterList.html',{'scrapcenterdata':scrapcenterdata})
def accept(request,did):
    data=tbl_scrapcenter.objects.get(id=did)
    data.scrap_status=1
    data.save()
    return render(request,'Administrator/ScrapcenterList.html',{"msg":"Verified"})
def reject(request,did):
    data=tbl_scrapcenter.objects.get(id=did)
    data.scrap_status=2
    data.save()
    return render(request,'Administrator/ScrapcenterList.html',{"msg": "Rejected"})
def Model(request):
    category=tbl_category.objects.all()
    modeldata=tbl_model.objects.all()
    branddata=tbl_brand.objects.all()
    if request.method=="POST":
        brandid=tbl_brand.objects.get(id=request.POST.get("brand"))
        modelname=request.POST.get("txt_name")
        tbl_model.objects.create(
            model_name=modelname,
            brand=brandid
        )
        return render(request,'Administrator/Model.html',{"msg": "Data Inserted"})
    else:
        return render(request,'Administrator/Model.html',{'modeldata':modeldata,'branddata':branddata,'category':category})

def AjaxBrand(request):
    category=request.GET.get("did")
    branddata=tbl_brand.objects.filter(category=category)
    return render(request,'Administrator/AjaxBrand.html',{'branddata':branddata})
def delmodel(request,did):
    tbl_model.objects.get(id=did).delete()
    #return redirect(request,'Administrator:Model)
    return render(request,'Administrator/Model.html',{"msg":"Data Deleted"})
def editmodel(request,eid):
    editdata=tbl_model.objects.get(id=eid)
    editcategory = editdata.brand.category.id
    category=tbl_category.objects.all()
    brand=tbl_brand.objects.filter(category=editcategory)
    if request.method=="POST":
        brandname=tbl_brand.objects.get(id=request.POST.get("brand"))
        name=request.POST.get("txt_name")
        editdata.model_name=name
        editdata.brand=brandname
        editdata.save()
        return render(request,'Administrator/Model.html',{"msg":"Data updated"})
    else:
        return render(request,'Administrator/Model.html',{'editdata':editdata,'category':category,'brand':brand})
def ScrapRate(request):
    category=tbl_category.objects.all()
    ratedata=tbl_scraprate.objects.all()
    if request.method=="POST":
        categoryid=tbl_category.objects.get(id=request.POST.get("category"))
        rate=request.POST.get("txt_rate")
        tbl_scraprate.objects.create(
            category=categoryid,
            scraprate_rate=rate
        )
        return render(request,'Administrator/ScrapRate.html',{"msg":"Data Inserted"})
    else:
        return render(request,'Administrator/ScrapRate.html',{'ratedata':ratedata,'category':category})
def delscraprate(request,did):
    tbl_scraprate.objects.get(id=did).delete()
    return render(request,'Administrator/ScrapRate.html',{"msg":"Data Deleted"})
def editscraprate(request,eid):
    editdata=tbl_scraprate.objects.get(id=eid)
    category=tbl_category.objects.all()
    if request.method=="POST":
        rate=request.POST.get("txt_rate")
        editdata.scraprate_rate=rate
        editdata.category=tbl_category.objects.get(id=request.POST.get("category"))
        editdata.save()
        return render(request,'Administrator/ScrapRate.html',{"msg":"Data updated"})
    else:
        return render(request,'Administrator/ScrapRate.html',{'editdata':editdata,'category':category})


    