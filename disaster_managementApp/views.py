

# Create your views here.
from datetime import datetime

import joblib
from django.contrib import auth
from django.contrib.auth.decorators import login_required
from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse
from django.shortcuts import render

from disaster_managementApp.models import *


def login_get(request):
    return render(request, "loginindex.html")

def register(request):
    ob=Camp.objects.all()
    return render(request, "index.html",{'val':ob})

def register_post(request):
    group_name = request.POST['textfield']
    ph_no1 = request.POST['textfield2']
    ph_no2 = request.POST['textfield3']
    Leader_name = request.POST['textfield4']
    email = request.POST['textfield5']
    camp = request.POST['select']
    username = request.POST['textfield6']
    password = request.POST['textfield7']


    if Emergency_response_team.objects.filter(Email=email).exists():
        return HttpResponse('''<script>alert('email already exsisits');window.location='/'</script>''')
    elif Emergency_response_team.objects.filter(Phoneno1=ph_no1).exists():
        return HttpResponse('''<script>alert('phone number 1 already exsisits');window.location='/'</script>''')
    elif Emergency_response_team.objects.filter(Phoneno2=ph_no2).exists():
        return HttpResponse('''<script>alert('phone number 2 already exsisits');window.location='/'</script>''')

    ob1 = Login()
    ob1.Username = username
    ob1.Password = password
    ob1.Type = 'emergency_response'
    ob1.save()


    ob=Emergency_response_team()
    ob.Camp_Name=camp
    ob.Groupname=group_name
    ob.Phoneno1=ph_no1
    ob.Phoneno2=ph_no2
    ob.Leadername=Leader_name
    ob.Email=email
    ob.Camp=Camp.objects.get(id=camp)
    ob.LOGIN=ob1
    ob.save()
    return HttpResponse('''<script>alert('Registered');window.location='/'</script>''')



def logout(request):
    auth.logout(request)
    return render(request, "loginindex.html")


def loginpost(request):
    username=request.POST['username']
    password=request.POST['password']
    var=Login.objects.filter(Username=username,Password=password)
    if var.exists():
        a=Login.objects.get(Username=username,Password=password)
        if a.Type =='admin':
            request.session['lid'] = a.id
            ob1=auth.authenticate(username='admin',password='123')
            if ob1 is not None:
                auth.login(request,ob1)
            return HttpResponse('''<script>alert('login successfull');window.location='Admin_home'</script>''')
        elif a.Type=='camp coordinator':
           request.session['lid']=a.id
           xx=Camp_coordinator.objects.get(LOGIN=a.id)
           request.session["campid"]=xx.Camp.id
           ob1 = auth.authenticate(username='admin', password='123')
           if ob1 is not None:
               auth.login(request, ob1)
           return HttpResponse('''<script>alert('login successfull');window.location='camp_coordintor_home'</script>''')
        elif a.Type=='emergency_response':
            request.session['lid']=a.id
            oob=Emergency_response_team.objects.get(LOGIN=a.id)
            request.session["lat"]=oob.Camp.Latitude
            request.session["lon"]=oob.Camp.Longitude

            return HttpResponse('''<script>alert('login successfull');window.location='emergency_home'</script>''')

        elif a.Type=='volunteer':
           request.session['lid']=a.id

           return HttpResponse('''<script>alert('login successfull');window.location='volunteer_home'</script>''')
        else:
            return HttpResponse('''<script>alert('INVALID');window.location='/'</script>''')
    else:
        return HttpResponse('''<script>alert('INVALID');window.location='/'</script>''')


@login_required(login_url='/')
def Admin_home(request):
    return render(request, "admin/admin_index.html")

@login_required(login_url='/')
def add_and_manage_cordinator(request):
    ob=Camp_coordinator.objects.all()
    return render(request, "admin/add & mange coordinator.html",{'val':ob})

@login_required(login_url='/')
def search_coordinator(request):
    camp=request.POST['textfield']
    ob=Camp_coordinator.objects.filter(Camp__Camp_Name__icontains=camp)
    return render(request, "admin/add & mange coordinator.html",{'val':ob})

@login_required(login_url='/')
def add_and_manage_camp(request):
    ob=Camp.objects.all()
    return render(request, "admin/add and manage camp.html",{'val':ob})

@login_required(login_url='/')
def search_camp(request):
    campname=request.POST['textfield']
    ob=Camp.objects.filter(Camp_Name__icontains=campname)
    return render(request, "admin/add and manage camp.html",{'val':ob})

@login_required(login_url='/')
def add_camp(request):
    return render(request, "admin/add camp.html")

@login_required(login_url='/')
def editcamp(request,id):
    request.session['caid']=id
    ob=Camp.objects.get(id=id)
    return render(request, "admin/editcamp.html",{'val':ob})


def edit_cam(request):
    name = request.POST['textfield']
    place = request.POST['textfield2']
    post = request.POST['textfield3']
    pin = request.POST['textfield4']
    phone = request.POST['textfield5']
    latitude = request.POST['textfield6']
    longitude = request.POST['textfield7']
    email = request.POST['textfield8']
    ob=Camp.objects.get(id=request.session['caid'])
    ob.Camp_Name=name
    ob.Place=place
    ob.Post=post
    ob.Pin=pin
    ob.Phone=phone
    ob.Latitude=latitude
    ob.Longitude=longitude
    ob.Email=email
    ob.save()
    return HttpResponse('''<script>alert('edited');window.location='add_and_manage_camp#about'</script>''')



def delete_camp(request,id):
    ob=Camp.objects.get(id=id)
    ob.delete()

    return HttpResponse('''<script>alert('deleted');window.location='/add_and_manage_camp#about'</script>''')

def add_camp_post(request):
    camp_name = request.POST['textfield']
    place = request.POST['textfield2']
    post = request.POST['textfield3']
    pin = request.POST['textfield4']
    phone = request.POST['textfield5']
    latitude = request.POST['textfield6']
    longitude = request.POST['textfield7']
    email = request.POST['textfield8']


    if Camp.objects.filter(Email=email).exists():
        return HttpResponse('''<script>alert('email already exsisits');window.location='/add_and_manage_camp'</script>''')
    elif Camp.objects.filter(Phone=phone).exists():
        return HttpResponse('''<script>alert('phone number  already exsisits');window.location='/add_and_manage_camp'</script>''')

    ob=Camp()
    ob.Camp_Name=camp_name
    ob.Place=place
    ob.Post=post
    ob.Pin=pin
    ob.Phone=phone
    ob.Latitude=latitude
    ob.Longitude=longitude
    ob.Email=email
    ob.save()
    return HttpResponse('''<script>alert('Added');window.location='/add_and_manage_camp'</script>''')


def add_notification(request):
    return render(request, "admin/add notification.html")


def send_notification(request):
    notification=request.POST['textfield']
    ob=Notification()
    ob.Notification=notification
    ob.Date=datetime.today()
    ob.Time=datetime.today()
    ob.save()
    return HttpResponse('''<script>alert('Notification sended');window.location='/Admin_home'</script>''')

def add_volunteer(request):
     return render(request, "admin/add volunteer.html")

def add_volunteer_post(request):
    Name = request.POST['textfield']
    Phone = request.POST['textfield2']
    Email = request.POST['textfield3']
    Gender = request.POST['radiobutton']
    add = request.POST['textfield70']
    Place = request.POST['textfield7']
    Post = request.POST['textfield8']
    Pin = request.POST['textfield9']
    Username = request.POST['textfield4']
    Password = request.POST['textfield5']


    ob=Login()
    ob.Username=Username
    ob.Password=Password
    ob.Type='volunteer'
    ob.save()

    if Volunteer.objects.filter(Email=Email).exists():
        return HttpResponse(
            '''<script>alert('email already exsisits');window.location='/add_and_manage_camp'</script>''')
    elif Camp.objects.filter(Phone=Phone).exists():
        return HttpResponse(
            '''<script>alert('phone number  already exsisits');window.location='/add_and_manage_camp'</script>''')

    ob1=Volunteer()
    ob1.LOGIN=ob
    ob1.Name=Name
    ob1.Phone=Phone
    ob1.Email=Email
    ob1.Gender=Gender
    ob1.Address=add
    ob1.Place=Place
    ob1.Post=Post
    ob1.Pin=Pin
    ob1.save()
    return HttpResponse('''<script>alert('Added');window.location='/manage_volunteer'</script>''')

def edit_volunteer_post(request):
    Name = request.POST['textfield']
    Phone = request.POST['textfield2']
    Email = request.POST['textfield3']
    Gender = request.POST['radiobutton']
    add = request.POST['textfield70']
    Place = request.POST['textfield7']
    Post = request.POST['textfield8']
    Pin = request.POST['textfield9']

    ob1 = Volunteer.objects.get(id=request.session['vid'])
    ob1.Name = Name
    ob1.Phone = Phone
    ob1.Email = Email
    ob1.Gender = Gender
    ob1.Address = add
    ob1.Place = Place
    ob1.Post = Post
    ob1.Pin = Pin
    ob1.save()
    return HttpResponse('''<script>alert('Edited');window.location='/manage_volunteer#about'</script>''')

def delete_volun(request,id):
    ob=Volunteer.objects.get(id=id)
    ob1=Login.objects.get(id=ob.LOGIN.id)
    ob1.delete()
    return HttpResponse('''<script>alert('delted');window.location='/manage_volunteer#about'</script>''')

# def add_camp_coordinator(request):
#     ob=Camp.objects.all()
#     return render(request, "admin/add & mange coordinator.html",{'val':ob})

def editcoordinator(request,id):
    request.session['coid'] = id
    ob =Camp_coordinator.objects.get(id=id)
    ob1=Camp.objects.all()
    return render(request, "admin/editcoordinator.html",{'val':ob,'val1':ob1})

def edit_coordinator(request):
    # camp_name = request.POST['select']
    firstname = request.POST['textfield']
    lastname = request.POST['textfield7']
    phone = request.POST['textfield2']
    place = request.POST['textfield8']
    post = request.POST['textfield9']
    pin = request.POST['textfield10']
    email = request.POST['textfield3']
    gender = request.POST['radiobutton']
    dob = request.POST['textfield4']
    ob=Camp_coordinator.objects.get(id=request.session['coid'])
    ob.First_name=firstname
    ob.Last_name=lastname
    ob.Phone=phone
    ob.Place=place
    ob.Post=post
    ob.Pin=pin
    ob.Gender=gender
    ob.Email=email
    ob.DOB=dob
    ob.save()
    return HttpResponse('''<script>alert('Edited');window.location='/add_and_manage_cordinator#about'</script>''')

def delete_camp_co(request, id):
     ob = Camp_coordinator.objects.get(id=id)
     ob1=Login.objects.get(id=ob.LOGIN.id)
     ob1.delete()
     return HttpResponse('''<script>alert('deleted');window.location='/add_and_manage_cordinator#about'</script>''')

def add_camp_coordinator(request):
    res=Camp.objects.all()
    return render(request,"admin/ADDcampcoordinator.html",{"val":res})

def add_camp_coordinator_post(request):
    camp_name = request.POST['select']
    firstname = request.POST['textfield']
    lastname = request.POST['textfield7']
    phone = request.POST['textfield2']
    place = request.POST['textfield8']
    post = request.POST['textfield9']
    pin = request.POST['textfield10']
    email = request.POST['textfield3']
    gender = request.POST['radiobutton']
    dob = request.POST['textfield4']
    username = request.POST['textfield5']
    password = request.POST['textfield6']

    ob1 = Login()
    ob1.Username=username
    ob1.Password=password
    ob1.Type="camp coordinator"
    ob1.save()

    ob = Camp_coordinator()
    ob.Camp_Name=camp_name
    ob.First_name=firstname
    ob.Last_name=lastname
    ob.Phone=phone
    ob.Place=place
    ob.Post=post
    ob.Pin=pin
    ob.Email=email
    ob.Gender=gender
    ob.DOB=dob
    ob.LOGIN=ob1
    ob.Camp=Camp.objects.get(id=camp_name)
    ob.save()
    return HttpResponse('''<script>alert('Added');window.location='/add_and_manage_cordinator'</script>''')

def add_new(request):
     ob=Camp.objects.all()
     return render(request, "admin/addnew.html",{'val':ob})

def add_new_post(request):
    camp = request.POST['select']
    guidline = request.POST['textfield']
    ob=Guildline()
    ob.Camp=Camp.objects.get(id=camp)
    ob.Guildline=guidline
    ob.Date=datetime.today()
    ob.Time=datetime.now()
    ob.save()
    return HttpResponse('''<script>alert('Added');window.location='/guildline_to_coordinator'</script>''')

def guildline_to_coordinator(request):
    ob=Guildline.objects.all()
    return render(request, "admin/guidlne to coordintor.html",{'val':ob})

def delete_guidline(request,id):
    ob = Guildline.objects.get(id=id)
    ob.delete()
    return HttpResponse('''<script>alert('deleted');window.location='/guildline_to_coordinator#about'</script>''')

def search_guildline(request):
    coordintor=request.POST['textfield']
    ob=Guildline.objects.filter(Camp__Camp_Name__icontains=coordintor)
    return render(request, "admin/guidlne to coordintor.html",{'val':ob})

def manage_volunteer(request):
    ob = Volunteer.objects.all()
    return render(request, "admin/manage volunteer.html",{'val':ob})


def edit_vol(request,id):
    ob=Volunteer.objects.get(id=id)
    request.session['vid']=id
    return render(request, "admin/edit volunteer.html",{'val':ob})

def search_volunteer(request):
    name=request.POST['textfield']
    ob=Volunteer.objects.filter(Name__icontains=name)
    return render(request, "admin/manage volunteer.html",{'val':ob})

def response(request,id):
    request.session['res_id']=id
    ob=Emergency_request.objects.get(id=id)
    return render(request, "admin/response.html",{'val':ob})

def responsess(request):
    res=request.POST['textfield']
    ob=Emergency_request.objects.get(id=request.session['res_id'])
    ob.Status=res
    ob.Date=datetime.today()
    ob.save()
    return HttpResponse('''<script>alert('Status updated');window.location='/verify_emg_request#about'</script>''')

def send_reply(request,id):
    request.session['sr']=id
    return render(request, "admin/send reply.html")

def sendreplypost(request):
    reply=request.POST['textfield']

    ob=Complaint.objects.get(id=request.session['sr'])
    ob.Reply=reply
    ob.save()
    return HttpResponse('''<script>alert('Reply Send');window.location='/view_compl#about'</script>''')

def verify_emg_request(request):
     ob =Emergency_request.objects.all()
     return render(request, "admin/verify emg request.html",{'val':ob})

def emg_date(request):
    date=request.POST['textfield']
    ob=Emergency_request.objects.filter(Date=date)
    return render(request, "admin/verify emg request.html", {'val': ob})

def view_compl(request):
    ob = Complaint.objects.all()
    return render(request, "admin/view compl.html",{'val':ob})

def search_date(request):
    date=request.POST['textfield']
    ob=Complaint.objects.filter(Date=date)
    return render(request, "admin/view compl.html",{'val':ob})
# //////////////////////////camp coordinator///////////

# @login_required(login_url='/')
def add_member(request):
     return render(request, "camp coordinator home/add member.html")

# @login_required(login_url='/')
def edit_member(request,id):
    ob=Member.objects.get(id=id)
    request.session['mid']=id
    return render(request, "camp coordinator home/edit member.html",{"val":ob})

# @login_required(login_url='/')
def edit_member_post(request):
    try:
        firstname = request.POST['textfield']
        lastname = request.POST['textfield2']
        gender = request.POST['radiobutton']
        Age = request.POST['textfield3']
        image = request.FILES['file']
        fs = FileSystemStorage()
        fsave=fs.save(image.name,image)
        id_mark = request.POST['textfield5']
        phone = request.POST['textfield6']

        ob=Member.objects.get(id=request.session['mid'])
        ob.Camp_coordinator=Camp_coordinator.objects.get(LOGIN__id=request.session['lid'])
        ob.First_name=firstname
        ob.Last_name=lastname
        ob.Phone=phone
        ob.Age=Age
        ob.Gender=gender
        ob.Id_mark=id_mark
        ob.Image=fsave
        ob.save()
        return HttpResponse('''<script>alert('Edited');window.location='/manage_member'</script>''')

    except:
        firstname = request.POST['textfield']
        lastname = request.POST['textfield2']
        gender = request.POST['radiobutton']
        Age = request.POST['textfield3']
        phone = request.POST['textfield6']
        id_mark = request.POST['textfield5']


        ob = Member.objects.get(id=request.session['mid'])
        ob.Camp_coordinator = Camp_coordinator.objects.get(LOGIN__id=request.session['lid'])
        ob.First_name = firstname
        ob.Last_name = lastname
        ob.Phone = phone
        ob.Age = Age
        ob.Gender = gender
        ob.Id_mark = id_mark
        ob.save()
        return HttpResponse('''<script>alert('Edited');window.location='/manage_member'</script>''')

# @login_required(login_url='/')
def delete_member(request,id):
    ob=Member.objects.get(id=id)
    ob.delete()
    return HttpResponse('''<script>alert('Deleted');window.location='/manage_member'</script>''')

# @login_required(login_url='/')
def addmemberpost(request):
    firstname = request.POST['textfield']
    lastname = request.POST['textfield2']
    gender = request.POST['radiobutton']
    Age = request.POST['textfield3']
    image = request.FILES['file']
    fs = FileSystemStorage()
    fsave=fs.save(image.name,image)
    aadhar = request.FILES['textfield5']
    id_save=fs.save(aadhar.name,aadhar)
    phone = request.POST['textfield6']

    ob=Member()
    ob.Camp_coordinator=Camp_coordinator.objects.get(LOGIN__id=request.session['lid'])
    ob.First_name=firstname
    ob.Last_name=lastname
    ob.Phone=phone
    ob.Age=Age
    ob.Gender=gender
    ob.Aadhar_id = id_save
    ob.Image=fsave
    ob.save()
    return HttpResponse('''<script>alert('Added');window.location='/manage_member'</script>''')

# @login_required(login_url='/')
def add_needs(request):
    ob=Stock.objects.filter(Camp_coordinator__LOGIN__id=request.session['lid'])
    return render(request, "camp coordinator home/add needs.html",{"val":ob})

# @login_required(login_url='/')
def addneedspost(request):
    name=request.POST['p']

    qty=request.POST['textfield3']

    obc=Camp_coordinator.objects.get(LOGIN__id=request.session['lid'])
    ob=Needs()
    # ob.Camp=Camp_coordinator.objects.get(LOGIN__id=request.session['lid'])
    ob.Camp=obc.Camp
    ob.Product=Stock.objects.get(id=name)

    ob.Quantity=qty
    ob.Date=datetime.today()
    ob.Status='pending'
    ob.save()
    return HttpResponse('''<script>alert('Added');window.location='/manage_needs'</script>''')

# @login_required(login_url='/')
def edit_needs(request,id):
    ob=Needs.objects.get(id=id)
    request.session['nid']=ob.id
    return render(request, "camp coordinator home/edit needs.html",{"val":ob,'date':str(ob.Date)})

# @login_required(login_url='/')
def editneedspost(request):
    qty=request.POST['textfield3']

    ob=Needs.objects.get(id=request.session['nid'])
    ob.Camp_coordinator=Camp_coordinator.objects.get(LOGIN__id=request.session['lid'])
    # ob.Product=Stock.objects.get(id=name)
    ob.Quantity=qty
    ob.Date=datetime.today()
    ob.save()
    return HttpResponse('''<script>alert('edited');window.location='/manage_needs'</script>''')

# @login_required(login_url='/')
def deleteneed(request,id):
    ob=Needs.objects.get(id=id)
    ob.delete()
    return HttpResponse('''<script>alert('Deleted');window.location='/manage_needs'</script>''')

# @login_required(login_url='/')
def stock_management(request):
    ob = Stock.objects.filter(Camp_coordinator__LOGIN__id=request.session['lid'])
    return render(request, "camp coordinator home/stockmanagemnt.html",{'val':ob})

# @login_required(login_url='/')
def add(request):
     return render(request, "camp coordinator home/add.html")

# @login_required(login_url='/')
def addpost(request):
    product=request.POST['textfield']
    image=request.FILES['file']
    fs = FileSystemStorage()
    fsave = fs.save(image.name, image)
    category=request.POST['textfield3']
    qty=request.POST['textfield4']

    ob=Stock()
    ob.Camp_coordinator=Camp_coordinator.objects.get(LOGIN__id=request.session['lid'])
    ob.Product_name=product
    ob.Image=fsave
    ob.Category=category
    ob.Quantity=qty
    ob.save()
    return HttpResponse('''<script>alert('Added');window.location='/stock_management'</script>''')

# @login_required(login_url='/')
def edit_product(request,id):
    ob=Stock.objects.get(id=id)
    request.session['pid']=id
    return render(request, "camp coordinator home/editproduct.html",{"val":ob})


# @login_required(login_url='/')
def edit_product_post(request):
    try:
        product = request.POST['textfield']
        image = request.FILES['file']
        fs = FileSystemStorage()
        fsave = fs.save(image.name, image)
        category = request.POST['textfield3']
        qty = request.POST['textfield4']

        ob = Stock.objects.get(id=request.session['pid'])

        ob.Camp_coordinator = Camp_coordinator.objects.get(LOGIN__id=request.session['lid'])
        ob.Product_name = product
        ob.Image = fsave
        ob.Category = category
        ob.Quantity = qty
        ob.save()
        return HttpResponse('''<script>alert('edited');window.location='/stock_management'</script>''')
    except:
        product = request.POST['textfield']
        category = request.POST['textfield3']
        qty = request.POST['textfield4']

        ob = Stock.objects.get(id=request.session['pid'])

        ob.Camp_coordinator = Camp_coordinator.objects.get(LOGIN__id=request.session['lid'])
        ob.Product_name = product
        ob.Category = category
        ob.Quantity = qty
        ob.save()
        return HttpResponse('''<script>alert('edited');window.location='/stock_management'</script>''')

# @login_required(login_url='/')
def search_product(request):
    product=request.POST['textfield']
    ob=Stock.objects.filter(Product_name__icontains=product)
    return render(request, "camp coordinator home/stockmanagemnt.html",{'val':ob})


# @login_required(login_url='/')
def delete_product(request,id):
    ob=Stock.objects.get(id=id)
    ob.delete()
    return HttpResponse('''<script>alert('Deleted');window.location='/stock_management'</script>''')
# ===========================================================================
def camp_coordintor_home(request):
     return render(request, "camp coordinator home/campcoordinatorindex.html")


def View_Guideline(request):
    ob=Guildline.objects.filter(Camp=request.session["campid"])
    return render(request, "camp coordinator home/View_guideline.html",{'val':ob})

def manage_member(request):
    ob=Member.objects.filter(Camp_coordinator__LOGIN__id=request.session['lid'])
    return render(request, "camp coordinator home/manage member.html",{'val':ob})

def search_member(request):
    name=request.POST['textfield']
    ob=Member.objects.filter(First_name__icontains=name)
    return render(request, "camp coordinator home/manage member.html",{'val':ob})

# @login_required(login_url='/')
def manage_needs(request):
    ob=Needs.objects.filter(Product__Camp_coordinator__LOGIN__id=request.session['lid'])
    ob1=Needs.objects.filter(Product__Camp_coordinator__LOGIN__id=request.session['lid'])
    return render(request, "camp coordinator home/manage needs.html",{'val':ob, 'val1': ob1})

# @login_required(login_url='/')
def searchneeds(request):
    category=request.POST['select']
    ob1=Needs.objects.filter(Product__Category=category)
    ob=Needs.objects.filter(Product__Camp_coordinator__LOGIN__id=request.session['lid'])
    return render(request, "camp coordinator home/manage needs.html",{'val':ob1, 'val1': ob, 'category': category })

# @login_required(login_url='/')
def send_m_rqst_and_view_response(request):
    ob=Medical_request.objects.all()
    return render(request, "camp coordinator home/send m rqst & view response.html",{'val':ob})

# @login_required(login_url='/')
def send_request(request):
     return render(request, "camp coordinator home/send request.html")

# @login_required(login_url='/')
def send_request_post(request):
    rquest=request.POST['textfield']
    date=request.POST['textfield2']

    ob=Medical_request()
    ob.LOGIN=Login.objects.get(id=request.session['lid'])
    ob.Request=rquest
    ob.Date=date
    ob.Status='pending'
    ob.save()
    return HttpResponse('''<script>alert('Sended');window.location='/send_m_rqst_and_view_response'</script>''')

# @login_required(login_url='/')
def search_date_rqst(request):
    date=request.POST['textfield']
    ob=Medical_request.objects.filter(Date=date)
    return render(request, "camp coordinator home/send m rqst & view response.html",{'val':ob})

# @login_required(login_url='/')
def medical_support(request):
    ob = Medical_support.objects.all()
    return render(request, "camp coordinator home/medical support.html",{'val':ob})

# @login_required(login_url='/')
def deletemedicalsupport(request,id):
    ob = Medical_support.objects.get(id=id)
    ob.delete()
    return HttpResponse('''<script>alert('Deleted');window.location='/medical_support'</script>''')


# @login_required(login_url='/')
def add_medical_need(request):
    return render(request, "camp coordinator home/add medical need.html")

# @login_required(login_url='/')
def add_medical_post(request):
    Medical_need=request.POST['textfield1']
    Details=request.POST['textfield2']

    ob=Medical_support()
    ob.Camp_coordinator=Camp_coordinator.objects.get(LOGIN__id=request.session['lid'])
    ob.Medical_need=Medical_need
    ob.Details=Details
    ob.Date=datetime.today()
    ob.save()
    return HttpResponse('''<script>alert('Added');window.location='/medical_support'</script>''')
#
# def logout(request):
#     return render(request, "admin/login.html")
# \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\volunteer home\\\\\\\\\\\\\\\\\\\\\\
@login_required(login_url='/')
def add_service(request):
     return render(request, "volunteer home/add service.html")

@login_required(login_url='/')
def add_service_post(request):
    service=request.POST['textfield']
    status=request.POST['textfield2']

    ob=Services()
    ob.Volunteer=Volunteer.objects.get(LOGIN__id=request.session['lid'])
    ob.Service=service
    ob.Status=status
    ob.save()
    return HttpResponse('''<script>alert('Added');window.location='/manage_service'</script>''')

def edit_service(request,id):
    ob=Services.objects.get(id=id)
    request.session['sid']=ob.id
    return render(request, "volunteer home/edit service.html",{"val":ob})

def edit_service_post(request):
    service=request.POST['textfield']
    status=request.POST['textfield2']

    ob=Services.objects.get(id=request.session['sid'])
    ob.Volunteer=Volunteer.objects.get(LOGIN__id=request.session['lid'])
    ob.Service=service
    ob.Status=status
    ob.save()
    return HttpResponse('''<script>alert('Edited');window.location='/manage_service'</script>''')

def delete_service(request,id):
    ob = Services.objects.get(id=id)
    ob.delete()
    return HttpResponse('''<script>alert('Deleted');window.location='/manage_service'</script>''')

def search_service(request):
    service=request.POST['textfield']
    ob=Services.objects.filter(Service__icontains=service)
    return render(request, "volunteer home/mange service.html",{'val':ob})

def collect_goods(request):
    ob=Goods.objects.all().order_by('-id')
    return render(request, "volunteer home/collect goods.html",{'val':ob})


def collect_goods_update(request,id):
    ob=Goods.objects.filter(id=id).update(status="collected")
    return collect_goods(request)

def searchdate(request):
    date = request.POST['textfield']
    ob = Goods.objects.filter(Date=date)
    return render(request, "volunteer home/collect goods.html",{'val':ob})

def manage_service(request):
    ob = Services.objects.filter(Volunteer__LOGIN__id=request.session['lid'])
    return render(request, "volunteer home/mange service.html",{'val':ob})

def medical_request1(request):
     return render(request, "volunteer home/medical request.html")

def send_medical_request(request):

    ob=Medical_support.objects.all().order_by('-id')
    print("-",ob)
    return render(request, "volunteer home/send medical request.html",{"val":ob})

# @login_required(login_url='/')
# def medicalsupportupdate(request,id):
#     Medical_support.objects.filter(id=id).update()


def send_medicalrqst_post(request):
    request1=request.POST['textfield']
    dd=request.POST['textfield2']
    ob=Medical_request()
    ob.LOGIN=Login.objects.get(id=request.session['lid'])
    ob.Request=request1
    ob.Date=dd
    ob.Status='pending'
    ob.save()
    return HttpResponse('''<script>alert('Sended');window.location='/send_medical_request'</script>''')

def status_update(request):
     return render(request, "volunteer home/status update.html")

def view_needs(request):
    ob=Needs.objects.all()
    return render(request, "volunteer home/view needs.html",{'val':ob})

def search_name(request):
    name=request.POST['textfield']
    ob=Needs.objects.filter(Camp__Camp_Name__icontains=name)
    return render(request, "volunteer home/view needs.html",{'val':ob})

# @login_required(login_url='/')
def volunteer_home(request):
     return render(request, "volunteer home/volunteerindex.html")

def emergency_home(request):
    return render(request, "emergency response team/emergencyindex.html")

def new_emg_rqst(request):
    ob=Emergency_request.objects.all()
    return render(request, "emergency response team/new emergency requerst.html",{'val':ob})

def accept_rqst(request,id):
    ob=Emergency_request.objects.get(id=id)
    ob.Status='accept'
    ob.save()
    return HttpResponse('''<script>alert('Accepted');window.location='/new_emg_rqst'</script>''')

def search_date_emgrqst(request):
    date=request.POST['textfield']
    ob=Emergency_request.objects.filter(Date=date)
    return render(request, "emergency response team/new emergency requerst.html",{'val':ob})

def view_medical_request(request):
    ob=Medical_request.objects.all()
    return render(request, "emergency response team/view medical request.html",{'val':ob})

def accept_medical_rqst(request,id):
    ob=Medical_request.objects.get(id=id)
    ob.Status='accept'
    ob.save()
    return HttpResponse('''<script>alert('Accepted');window.location='/view_medical_request'</script>''')


def search_date_medicalrqst(request):
    date=request.POST['textfield']
    ob=Medical_request.objects.filter(Date=date)
    return render(request, "emergency response team/view medical request.html",{'val':ob})

def view_noticication(request):
    ob=Notification.objects.all()
    return render(request, "emergency response team/view notification.html",{'val':ob})

def search_date_noti(request):
    date=request.POST['textfield']
    ob=Notification.objects.filter(Date=date)
    return render(request, "emergency response team/view notification.html",{'val':ob})


def main(request):
    return render(request,"index.html")

def loadPredict(request):
    return render(request,'emergency response team/predict.html')

def predict(request):
    v1=request.POST['textfield']
    v2=request.POST['textfield2']
    v3=request.POST['textfield3']
    v4=request.POST['textfield4']
    v5=request.POST['textfield5']
    v6=request.POST['textfield6']
    v7=request.POST['textfield7']
    v8=request.POST['select']
    v9=request.POST['textfield8']
    row=[float(v1),
         float(v2),
         float(v3),
         float(v4),
         float(v5),
         float(v6),
         float(v7),
         float(v8),
         float(v9)]
    knn=joblib.load("knn-model.joblib")
    res=knn.predict([row])
    print(res,"++++++++++++++++++")
    if res[0]==0:
        return  render(request,"emergency response team/result.html",{'val':"Non-landslide"})
    else:
        return render(request,"emergency response team/result.html", {'val':"Landslide"})

def add_alert_ert(request):
    return render(request, "emergency response team/add Alert.html")


def add_alert_ert_post(request):
    alert = request.POST['textfield']

    lati = request.POST['textfield2']
    longi = request.POST['textfield3']

    print(request.session['lid'])
    ob = Disaster_Alert()
    ob.emergency_response_team = Emergency_response_team.objects.get(LOGIN__id=request.session['lid'])
    ob.Alert = alert
    ob.Date = datetime.today()
    ob.Latitude = lati
    ob.Longitude = longi
    ob.save()
    return HttpResponse('''<script>alert('Added');window.location='/view_alert_ert#about'</script>''')



def view_alert_ert(request):
    ob=Disaster_Alert.objects.filter(emergency_response_team__LOGIN__id=request.session['lid'])
    return render(request, "emergency response team/view_alert.html",{'val':ob})






# ////////////////////////////////////////////android////////////////////////////////////////////////



from django.core import serializers
import json
from django.http import JsonResponse

def logincode(request):
     print(request.POST)
     un=request.POST['uname']
     pwd=request.POST['pswd']
     print(un,pwd)
     try:
         users = Login.objects.get(Username=un,Password=pwd,Type='user')


         if users is None:
                data = {"task": "invalid"}
         else:
                print("in user function")
                data = {"task":"valid","lid":users.id}
         r = json.dumps(data)
         print (r)
         return HttpResponse(r)
     except:
         data = {"task": "invalid"}
         r = json.dumps(data)
         print(r)
         return HttpResponse(r)




def user_registration(request):
    print(request.POST)
    Fname=request.POST['fname']
    Lname=request.POST['lname']
    place= request.POST['place']
    post = request.POST['post']
    pin = request.POST['pin']
    Age = request.POST['Age']
    phone = request.POST['phone']
    gender = request.POST['gender']
    email = request.POST['email']
    uname = request.POST['username']
    passwd = request.POST['password']

    lob = Login()
    lob.Username = uname
    lob.Password = passwd
    lob.Type = 'user'
    lob.save()

    userob = Public()
    userob.First_name = Fname
    userob.Last_name = Lname
    userob.Age = Age
    userob.Place = place
    userob.Post = post
    userob.Pin = pin
    userob.Phone = phone
    userob.Gender = gender
    userob.email = email
    userob.LOGIN=lob
    userob.save()
    data = {"task": "ok"}
    r = json.dumps(data)
    print(r)
    return HttpResponse(r)

def view_camp(request):
    # lat1 = 11.5678
    # lon1 = 75.3456
    try:

        lat1 = float(request.POST['lat'])

        lon1 = float(request.POST['lon'])
        print("lattt", lat1, "longgg", lon1)

        from math import sin, cos, sqrt, atan2, radians
        ob = Camp.objects.all()
        # r=["sample"]
        data = []
        for i in ob:

            lat2 = float(i.Latitude)
            lon2 = float(i.Longitude)
            # Approximate radius of earth in km
            R = 6373.0

            # lat1 = radians(lat1)
            # lon1 = radians(lon1)
            # lat2 = radians(lat2)
            # lon2 = radians(lon2)

            dlon = lon2 - lon1
            dlat = lat2 - lat1

            a = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
            c = 2 * atan2(sqrt(a), sqrt(1 - a))

            distance = R * c
            print(i)
            print(distance, "cccccc========")

            if distance < 1000:

                    row = {"name": i.Camp_Name, "Place": i.Place, "Post": i.Post, "Pin": i.Pin, "Phone": i.Phone,
                           "Latitude": i.Latitude, "Longitude": i.Longitude, "Email": i.Email, "id": i.id}

                    data.append(row)
        print(data, "camppp=============")

        # ob = Camp.objects.all()
        # print(ob)
        #
        # data = []
        # for i in ob:
        #     row = {"name": i.Camp_Name,"Place": i.Place ,"Post": i.Post, "Pin": i.Pin,"Phone": i.Phone, "Latitude": i.Latitude,"Longitude": i.Longitude,"Email": i.Email,"id":i.id}
        #
        #     data.append(row)
        r = json.dumps(data)
        return HttpResponse(r)

    except Exception as e:
        print("-----------",e)
        data={"task":"no"}
        r = json.dumps(data)

        return HttpResponse(r)


def view_needs_and(request):
    id=request.POST['id']
    print("---",id)
    ob = Needs.objects.filter(Status='pending',Camp__id=id)
    print(ob)

    data = []
    for i in ob:
        row = {"Product": i.Product.Product_name, "Type": i.Product.Category,"Quantity": i.Quantity, "Date": str(i.Date),"id":i.id}

        data.append(row)
    r = json.dumps(data)
    return HttpResponse(r)




def send_complaint(request):
    print(request.POST)
    user=request.POST['user']
    complaint= request.POST['complaint']

    obe = Complaint()
    obe.Complaint = complaint

    obe.Date = datetime.now().strftime("%Y-%m-%d")
    obe.Reply ="pending"
    obe.LOGIN =Login.objects.get(id=user)
    obe.save()
    data = {"task": "valid"}
    r = json.dumps(data)
    print(r)
    return HttpResponse(r)


def view_complaint_s(request):
    user=request.POST['user']

    ob = Complaint.objects.filter(LOGIN__id = user)
    print(ob)

    data = []
    for i in ob:
        row = {"complaint": i.Complaint,"date":str(i.Date),"reply": i.Reply}

        data.append(row)
    r = json.dumps(data)
    return HttpResponse(r)




def send_goods(request):

    lid=request.POST['lid']
    Name= request.POST['Name']
    Quantity= request.POST['Quantity']
    needid= request.POST['needid']

    obe = Goods()
    obe.Public =Public.objects.get(LOGIN=lid)

    obe.Name = Name
    obe.Quantity = Quantity

    obe.Date = datetime.now().strftime("%Y-%m-%d")
    obe.Category ="Category"
    obe.NEEDS_id =needid
    obe.save()
    data = {"task": "valid"}
    r = json.dumps(data)
    print(r)
    return HttpResponse(r)




def view_goods_and(request):
    user=request.POST['user']

    ob = Goods.objects.filter(Public__LOGIN__id = user)
    print(ob)

    data = []
    for i in ob:
        row = {"Name": i.Name,"Date":str(i.Date),"Quantity": i.Quantity,"Category":i.Category}

        data.append(row)
    r = json.dumps(data)
    return HttpResponse(r)



def view_emg_and(request):
    lid=request.POST['lid']

    ob = Emergency_request.objects.filter(Public__LOGIN__id=lid)
    print(ob)

    data = []
    for i in ob:
        row = {"Request": i.Request,"Time":str(i.Time),"Date":str(i.Date),"Status": i.Status}

        data.append(row)
    r = json.dumps(data)
    return HttpResponse(r)

def view_emg_p(request):
    lid=request.POST['lid']

    ob = Emergency_request.objects.filter(Public__LOGIN__id=lid)
    print(ob)

    data = []
    for i in ob:
        row = {"Request": i.Request,"Time":str(i.Time),"Date":str(i.Date),"Status": i.Status}

        data.append(row)
    r = json.dumps(data)
    return HttpResponse(r)

def updatelocation(request):
    # print(request.POST,"KKKKKKKKKKKKKKKKKKKKKKKKKK")
    lat = request.POST['lat']
    lon = request.POST['lon']
    aid = request.POST['lid']
    try:
        ob=Location.objects.get(LOGIN__id=aid)
        ob.Latitude=lat
        ob.Longitude=lon
        ob.save()
        # print("===============")
        return JsonResponse({"task": "ok"})
    except:
        ob = Location()
        ob.Latitude = lat
        ob.Longitude = lon
        ob.LOGIN = Login.objects.get(id=aid)
        ob.save()
        # print("+++++++++++++++++")
        return JsonResponse({"task": "ok"})

def calculate_distance(request):
    # print(request.POST,"$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$")
    lat1=11.5678
    lon1=75.3456
    try:

        lat1=float(request.POST['latitude'])
        lon1=float(request.POST['longitude'])
        lastid=request.POST['lastid']
        print("---lastid=",lastid)
    except:
        pass
    from math import sin, cos, sqrt, atan2, radians
    ob=Disaster_Alert.objects.filter(id__gt=lastid)
    # r=["sample"]
    r=[]
    for i in ob:

        lat2=i.Latitude
        lon2=i.Longitude
    # Approximate radius of earth in km
        R = 6373.0

        # lat1 = radians(lat1)
        # lon1 = radians(lon1)
        # lat2 = radians(lat2)
        # lon2 = radians(lon2)

        dlon = lon2 - lon1
        dlat = lat2 - lat1

        a = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
        c = 2 * atan2(sqrt(a), sqrt(1 - a))

        distance = R * c
        print(i)
        # print(distance,"========")
        if distance<1000:
            r.append({"id":i.id,"alert":i.Alert})
    # print(r,"=============")
    data=json.dumps(r)
    if len(r)>0:

        return HttpResponse(data)
    else:
        return JsonResponse({"status": "na"})


def send_emg_msg(request):
    print(request.POST)
    lid=request.POST['lid']
    Latitude= request.POST['Latitude']
    Longitude= request.POST['Longitude']
    ms= request.POST['req']

    obe = Emergency_request()
    obe.Public =Public.objects.get(LOGIN__id=lid)

    obe.Request = ms
    obe.Status = 'Pending'
    obe.Latitude = Latitude
    obe.Longitude = Longitude

    obe.Date = datetime.now().strftime("%Y-%m-%d")
    obe.Time = datetime.now()
    obe.save()
    data = {"task": "valid"}
    r = json.dumps(data)
    print(r)
    return HttpResponse(r)




