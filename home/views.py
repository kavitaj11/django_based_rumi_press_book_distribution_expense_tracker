from django.shortcuts import render,HttpResponse,redirect
from django.contrib import messages
from django.contrib.auth import authenticate ,logout
from django.contrib.auth import login as dj_login
from django.contrib.auth.models import User
from .models import BookDistribution,UserProfile
from django.contrib.sessions.models import Session
from django.core.paginator import Paginator, EmptyPage , PageNotAnInteger
from django.db.models import Sum
from django.http import JsonResponse
import datetime
from django.utils import timezone
# Create your views here.
def home(request):
    if request.session.has_key('is_logged'):
        return redirect('/index')
    return render(request,'home/login.html')
   # return HttpResponse('This is home')
def index(request):
    if request.session.has_key('is_logged'):
        user_id = request.session["user_id"]
        user = User.objects.get(id=user_id)
        addmoney_info = BookDistribution.objects.filter(user=user).order_by('-Date')
        paginator = Paginator(addmoney_info , 4)
        page_number = request.GET.get('page')
        page_obj = Paginator.get_page(paginator,page_number)
        context = {
            # 'add_info' : addmoney_info,
           'page_obj' : page_obj
        }
    #if request.session.has_key('is_logged'):
        return render(request,'home/index.html',context)
    return redirect('home')
    #return HttpResponse('This is blog')
def register(request):
    return render(request,'home/register.html')
    #return HttpResponse('This is blog')
def password(request):
    return render(request,'home/password.html')

def charts(request):
    return render(request,'home/charts.html')
def search(request):
    if request.session.has_key('is_logged'):
        user_id = request.session["user_id"]
        user = User.objects.get(id=user_id)
        fromdate = request.GET['fromdate']
        todate = request.GET['todate']
        addmoney = BookDistribution.objects.filter(user=user, Date__range=[fromdate,todate]).order_by('-Date')
        return render(request,'home/tables.html',{'addmoney':addmoney})
    return redirect('home')
def tables(request):
    if request.session.has_key('is_logged'):
        user_id = request.session["user_id"]
        user = User.objects.get(id=user_id)
        fromdate = request.POST.get('fromdate')
        todate = request.POST.get('todate')
        addmoney = BookDistribution.objects.filter(user=user).order_by('-Date')
        return render(request,'home/tables.html',{'addmoney':addmoney})
    return redirect('home')
def addmoney(request):
    from datetime import date
    context = {'today': date.today()}
    return render(request,'home/add-distribution.html', context)

def profile(request):
    print("PROFILE VIEW ACCESSED")
    print("Session keys:", list(request.session.keys()))
    print("Is logged:", request.session.get('is_logged', False))
    
    if request.session.has_key('is_logged'):
        user_id = request.session["user_id"]
        user1 = User.objects.get(id=user_id)
        print(f"User authenticated: {user1.username}")
        
        # Handle photo upload
        if request.method == "POST":
            print("="*50)
            print("POST REQUEST RECEIVED")
            print("POST data:", dict(request.POST))
            print("FILES data:", dict(request.FILES))
            print("User:", user1.username)
            print("="*50)
            
            if 'upload_photo' in request.POST:
                print("UPLOAD PHOTO BUTTON DETECTED")
                if request.FILES.get('profile_image'):
                    uploaded_file = request.FILES['profile_image']
                    print(f"File found: {uploaded_file.name}, Size: {uploaded_file.size} bytes")
                    try:
                        # Save the image
                        user1.userprofile.image = uploaded_file
                        user1.userprofile.save()
                        print("IMAGE SAVED SUCCESSFULLY")
                        messages.success(request, "Profile photo updated successfully!")
                        return redirect('/profile')
                    except Exception as e:
                        print(f"ERROR SAVING IMAGE: {e}")
                        messages.error(request, f"Error uploading image: {str(e)}")
                else:
                    print("NO FILE SELECTED")
                    messages.error(request, "Please select an image file.")
            else:
                print("NO UPLOAD_PHOTO BUTTON FOUND")
                print("Available POST keys:", list(request.POST.keys()))
        
        # Calculate book distribution statistics
        from django.db.models import Count, Sum, Avg
        user_expenses = BookDistribution.objects.filter(user=user1)
        
        book_count = user_expenses.count()
        total_expenses_cents = user_expenses.aggregate(total=Sum('quantity'))['total'] or 0
        total_expenses = total_expenses_cents / 100  # Convert cents to dollars
        
        avg_expense_cents = user_expenses.aggregate(avg=Avg('quantity'))['avg'] or 0
        avg_expense = avg_expense_cents / 100  # Convert cents to dollars
        
        context = {
            'book_count': book_count,
            'total_expenses': total_expenses,
            'avg_expense': avg_expense
        }
        
        return render(request,'home/profile.html', context)
    else:
        print("USER NOT LOGGED IN - REDIRECTING TO HOME")
        print("Available session data:", dict(request.session))
    return redirect('/')

def profile_edit(request,id):
    if request.session.has_key('is_logged'):
        add = User.objects.get(id=id)
        # user_id = request.session["user_id"]
        # user1 = User.objects.get(id=user_id)
        return render(request,'home/profile_edit.html',{'add':add})
    return redirect("/home")

def profile_update(request,id):
    if request.session.has_key('is_logged'):
        if request.method == "POST":
            user = User.objects.get(id=id)
            user.first_name = request.POST["fname"]
            user.last_name = request.POST["lname"]
            user.email = request.POST["email"]
            user.userprofile.Savings = request.POST["Savings"]
            user.userprofile.income = request.POST["income"]
            user.userprofile.profession = request.POST["profession"]
            user.userprofile.save()
            user.save()
            return redirect("/profile")
    return redirect("/home")   

def handleSignup(request):
    if request.method =='POST':
            # get the post parameters
            uname = request.POST["uname"]
            fname=request.POST["fname"]
            lname=request.POST["lname"]
            email = request.POST["email"]
            profession = request.POST['profession']
            Savings = request.POST['Savings']
            income = request.POST['income']
            pass1 = request.POST["pass1"]
            pass2 = request.POST["pass2"]
            profile = UserProfile(Savings = Savings,profession=profession,income=income)
            # check for errors in input
            if request.method == 'POST':
                try:
                    user_exists = User.objects.get(username=request.POST['uname'])
                    messages.error(request," Username already taken, Try something else!!!")
                    return redirect("/register")    
                except User.DoesNotExist:
                    if len(uname)>15:
                        messages.error(request," Username must be max 15 characters, Please try again")
                        return redirect("/register")
            
                    if not uname.isalnum():
                        messages.error(request," Username should only contain letters and numbers, Please try again")
                        return redirect("/register")
            
                    if pass1 != pass2:
                        messages.error(request," Password do not match, Please try again")
                        return redirect("/register")
            
            # create the user
            user = User.objects.create_user(uname, email, pass1)
            user.first_name=fname
            user.last_name=lname
            user.email = email
            # profile = UserProfile.objects.all()

            user.save()
            # p1=profile.save(commit=False)
            profile.user = user
            profile.save()
            
            # Copy all expense records from root user to new user
            try:
                root_user = User.objects.filter(username='root').first()
                if root_user:
                    root_expenses = BookDistribution.objects.filter(user=root_user)
                    for expense in root_expenses:
                        BookDistribution.objects.create(
                            user=user,
                            add_money=expense.add_money,
                            quantity=expense.quantity,
                            Date=expense.Date,
                            Category=expense.Category
                        )
            except Exception as e:
                pass  # Continue even if copying fails
            
            messages.success(request," Your account has been successfully created")
            return redirect("/")
    else:
        return HttpResponse('404 - NOT FOUND ')
    return redirect('/login')

def handlelogin(request):
    if request.method =='POST':
        # get the post parameters
        loginuname = request.POST["loginuname"]
        loginpassword1=request.POST["loginpassword1"]
        user = authenticate(username=loginuname, password=loginpassword1)
        if user is not None:
            dj_login(request, user)
            request.session['is_logged'] = True
            user = request.user.id 
            request.session["user_id"] = user
            messages.success(request, " Successfully logged in")
            return redirect('/index')
        else:
            messages.error(request," Invalid Credentials, Please try again")  
            return redirect("/")  
    return HttpResponse('404-not found')
def handleLogout(request):
        del request.session['is_logged']
        del request.session["user_id"] 
        logout(request)
        messages.success(request, " Successfully logged out")
        return redirect('home')

#add money form
def addmoney_submission(request):
    if request.session.has_key('is_logged'):
        if request.method == "POST":
            user_id = request.session["user_id"]
            user1 = User.objects.get(id=user_id)
            addmoney_info1 = BookDistribution.objects.filter(user=user1).order_by('-Date')
            add_money = request.POST["add_money"]
            
            # Convert dollars to cents for storage
            quantity_dollars = float(request.POST["quantity"])
            quantity = int(quantity_dollars * 100)
            
            # Validate and get the date
            Date = request.POST.get("Date")
            if not Date or Date.strip() == "":
                # If no date provided, use today's date
                from datetime import date
                Date = date.today()
            
            Category = request.POST["Category"]
            
            # Get book information from form
            book_title = request.POST.get("book_title", "")
            book_authors = request.POST.get("book_authors", "")
            book_publisher = request.POST.get("book_publisher", "")
            book_category = request.POST.get("book_category", "")
            book_id = request.POST.get("book_id", "")
            
            add = BookDistribution(
                user=user1,
                add_money=add_money,
                quantity=quantity,
                Date=Date,
                Category=Category,
                book_title=book_title,
                book_authors=book_authors,
                book_publisher=book_publisher,
                book_category=book_category,
                book_id=book_id
            )
            add.save()
            paginator = Paginator(addmoney_info1, 4)
            page_number = request.GET.get('page')
            page_obj = Paginator.get_page(paginator,page_number)
            context = {
                'page_obj' : page_obj
                }
            return render(request,'home/index.html',context)
    return redirect('/index')
def addmoney_update(request,id):
    if request.session.has_key('is_logged'):
        if request.method == "POST":
            add  = BookDistribution.objects.get(id=id)
            add.add_money = request.POST["add_money"]
            
            # Convert dollars to cents for storage
            quantity_dollars = float(request.POST["quantity"])
            add.quantity = int(quantity_dollars * 100)
            
            add.Date = request.POST["Date"]
            add.Category = request.POST["Category"]
            
            # Update book fields if they exist in the form
            if "book_title" in request.POST:
                add.book_title = request.POST["book_title"]
            if "book_authors" in request.POST:
                add.book_authors = request.POST["book_authors"]
            if "book_publisher" in request.POST:
                add.book_publisher = request.POST["book_publisher"]
            if "book_category" in request.POST:
                add.book_category = request.POST["book_category"]
            if "book_id" in request.POST:
                add.book_id = request.POST["book_id"]
                
            add.save()
            return redirect("/index")
    return redirect("/home")        

def expense_edit(request,id):
    if request.session.has_key('is_logged'):
        addmoney_info = BookDistribution.objects.get(id=id)
        user_id = request.session["user_id"]
        user1 = User.objects.get(id=user_id)
        return render(request,'home/expense_edit.html',{'addmoney_info':addmoney_info})
    return redirect("/home")  

def expense_delete(request,id):
    if request.session.has_key('is_logged'):
        addmoney_info = BookDistribution.objects.get(id=id)
        addmoney_info.delete()
        return redirect("/index")
    return redirect("/home")  

def expense_month(request):
    print("EXPENSE_MONTH VIEW CALLED")
    if not request.session.has_key('is_logged') or not request.session.has_key('user_id'):
        print("User not logged in for monthly chart")
        return JsonResponse({'expense_category_data': {}}, safe=False)
    
    todays_date = datetime.date.today()
    one_month_ago = todays_date-datetime.timedelta(days=30)
    user_id = request.session["user_id"]
    user1 = User.objects.get(id=user_id)
    print(f"Monthly chart for user: {user1.username}")
    
    addmoney = list(BookDistribution.objects.filter(user = user1,Date__gte=one_month_ago,Date__lte=todays_date))
    print(f"Monthly records found: {len(addmoney)}")
    
    if not addmoney:
        print("No monthly records found")
        return JsonResponse({'expense_category_data': {}}, safe=False)
    
    # Initialize Ed-tech book distribution categories
    finalrep = {}
    
    # Count quantities by actual category for expenses
    for record in addmoney:
        if record.add_money == "Expense":
            # Use book_category if available, otherwise fall back to Category
            category = record.book_category if record.book_category else record.Category
            
            # Map to Ed-tech appropriate categories
            if not category or category in ['Other', 'Entertainment']:
                category = 'Technology Books'
            elif 'Science' in str(category):
                category = 'Science & Research' 
            elif 'Business' in str(category) or 'Analytics' in str(category):
                category = 'Business Analytics'
            elif 'Education' in str(category) or 'Educational' in str(category):
                category = 'Educational Resources'
            elif 'Programming' in str(category) or 'Python' in str(category) or 'Data' in str(category):
                category = 'Programming & Development'
            elif 'Math' in str(category) or 'Statistics' in str(category):
                category = 'Mathematics & Statistics'
            elif 'AI' in str(category) or 'Machine Learning' in str(category):
                category = 'AI/ML Resources'
            else:
                category = 'General Ed-tech'
            
            if category in finalrep:
                finalrep[category] += record.quantity
            else:
                finalrep[category] = record.quantity
    
    # Remove categories with zero values
    finalrep = {k: v for k, v in finalrep.items() if v > 0}
    
    print(f"Final monthly chart data: {finalrep}")
    return JsonResponse({'expense_category_data': finalrep}, safe=False)


def stats(request):
    if request.session.has_key('is_logged') :
        todays_date = datetime.date.today()
        one_month_ago = todays_date-datetime.timedelta(days=30)
        user_id = request.session["user_id"]
        user1 = User.objects.get(id=user_id)
        addmoney_info = BookDistribution.objects.filter(user = user1,Date__gte=one_month_ago,Date__lte=todays_date)
        sum = 0 
        for i in addmoney_info:
            if i.add_money == 'Expense':
                sum=sum+i.quantity
        addmoney_info.sum = sum
        sum1 = 0 
        for i in addmoney_info:
            if i.add_money == 'Income':
                sum1 =sum1+i.quantity
        addmoney_info.sum1 = sum1
        x= user1.userprofile.Savings+addmoney_info.sum1 - addmoney_info.sum
        y= user1.userprofile.Savings+addmoney_info.sum1 - addmoney_info.sum
        if x<0:
            messages.warning(request,'Your expenses exceeded your savings')
            x = 0
        if x>0:
            y = 0
        addmoney_info.x = abs(x)
        addmoney_info.y = abs(y)
        return render(request,'home/stats.html',{'addmoney':addmoney_info})

def expense_week(request):
    print("EXPENSE_WEEK VIEW CALLED")
    if not request.session.has_key('is_logged') or not request.session.has_key('user_id'):
        print("User not logged in for weekly chart")
        return JsonResponse({'expense_category_data': {}}, safe=False)
    
    user_id = request.session["user_id"]
    user1 = User.objects.get(id=user_id)
    print(f"Weekly chart for user: {user1.username}")
    
    # Get all user records first
    all_records = BookDistribution.objects.filter(user=user1)
    
    # Try to get recent data first (last 6 months)
    todays_date = datetime.date.today()
    six_months_ago = todays_date - datetime.timedelta(days=180)
    recent_records = all_records.filter(Date__gte=six_months_ago, Date__lte=todays_date)
    
    # If no recent data, get latest 100 records
    if not recent_records.exists():
        addmoney = list(all_records.order_by('-Date')[:100])
    else:
        addmoney = list(recent_records)
    
    print(f"Weekly records found: {len(addmoney)}")
    
    if not addmoney:
        print("No weekly records found")
        return JsonResponse({'expense_category_data': {}}, safe=False)
    
    # Initialize Ed-tech book distribution categories
    finalrep = {}
    
    # Count quantities by actual category for expenses
    for record in addmoney:
        if record.add_money == "Expense":
            # Use book_category if available, otherwise fall back to Category
            category = record.book_category if record.book_category else record.Category
            
            # Map to Ed-tech appropriate categories
            if not category or category in ['Other', 'Entertainment']:
                category = 'Technology Books'
            elif 'Science' in str(category):
                category = 'Science & Research' 
            elif 'Business' in str(category) or 'Analytics' in str(category):
                category = 'Business Analytics'
            elif 'Education' in str(category) or 'Educational' in str(category):
                category = 'Educational Resources'
            elif 'Programming' in str(category) or 'Python' in str(category) or 'Data' in str(category):
                category = 'Programming & Development'
            elif 'Math' in str(category) or 'Statistics' in str(category):
                category = 'Mathematics & Statistics'
            elif 'AI' in str(category) or 'Machine Learning' in str(category):
                category = 'AI/ML Resources'
            else:
                category = 'General Ed-tech'
            
            if category in finalrep:
                finalrep[category] += record.quantity
            else:
                finalrep[category] = record.quantity
    
    # Remove categories with zero values
    finalrep = {k: v for k, v in finalrep.items() if v > 0}
    
    print(f"Final weekly chart data: {finalrep}")
    return JsonResponse({'expense_category_data': finalrep}, safe=False)
    
def weekly(request):
    if request.session.has_key('is_logged'):
        todays_date = datetime.date.today()
        one_week_ago = todays_date-datetime.timedelta(days=7)
        user_id = request.session["user_id"]
        user1 = User.objects.get(id=user_id)
        addmoney_info = BookDistribution.objects.filter(user = user1,Date__gte=one_week_ago,Date__lte=todays_date)
        sum = 0 
        for i in addmoney_info:
            if i.add_money == 'Expense':
                sum=sum+i.quantity
        addmoney_info.sum = sum
        sum1 = 0 
        for i in addmoney_info:
            if i.add_money == 'Income':
                sum1 =sum1+i.quantity
        addmoney_info.sum1 = sum1
        x= user1.userprofile.Savings+addmoney_info.sum1 - addmoney_info.sum
        y= user1.userprofile.Savings+addmoney_info.sum1 - addmoney_info.sum
        if x<0:
            messages.warning(request,'Your expenses exceeded your savings')
            x = 0
        if x>0:
            y = 0
        addmoney_info.x = abs(x)
        addmoney_info.y = abs(y)
        return render(request,'home/weekly.html',{'addmoney_info':addmoney_info})
    else:
        return redirect('/')

def check(request):
    if request.method == 'POST':
        user_exists = User.objects.filter(email=request.POST['email'])
        messages.error(request,"Email not registered, TRY AGAIN!!!")
        return redirect("/reset_password")

def info_year(request):
    print("INFO_YEAR VIEW CALLED")
    if not request.session.has_key('is_logged') or not request.session.has_key('user_id'):
        print("User not logged in for yearly chart")
        return JsonResponse({'expense_category_data': {}}, safe=False)
    
    user_id = request.session["user_id"]
    user1 = User.objects.get(id=user_id)
    print(f"Yearly chart for user: {user1.username}")
    
    # Get all book distribution data for yearly view
    addmoney = list(BookDistribution.objects.filter(user=user1))
    print(f"Total records found: {len(addmoney)}")
    
    if not addmoney:
        print("No records found for yearly chart")
        return JsonResponse({'expense_category_data': {}}, safe=False)
    
    # Initialize Ed-tech book distribution categories
    finalrep = {}
    
    # Count quantities by actual category for expenses
    for record in addmoney:
        if record.add_money == "Expense":
            # Use book_category if available, otherwise fall back to Category
            category = record.book_category if record.book_category else record.Category
            
            # Map to Ed-tech appropriate categories
            if not category or category in ['Other', 'Entertainment']:
                category = 'Technology Books'
            elif 'Science' in str(category):
                category = 'Science & Research' 
            elif 'Business' in str(category) or 'Analytics' in str(category):
                category = 'Business Analytics'
            elif 'Education' in str(category) or 'Educational' in str(category):
                category = 'Educational Resources'
            elif 'Programming' in str(category) or 'Python' in str(category) or 'Data' in str(category):
                category = 'Programming & Development'
            elif 'Math' in str(category) or 'Statistics' in str(category):
                category = 'Mathematics & Statistics'
            elif 'AI' in str(category) or 'Machine Learning' in str(category):
                category = 'AI/ML Resources'
            else:
                category = 'General Ed-tech'
            
            if category in finalrep:
                finalrep[category] += record.quantity
            else:
                finalrep[category] = record.quantity
    
    # Remove categories with zero values
    finalrep = {k: v for k, v in finalrep.items() if v > 0}
    
    print(f"Final yearly chart data: {finalrep}")
    return JsonResponse({'expense_category_data': finalrep}, safe=False)

def info(request):
    if request.session.has_key('is_logged'):
        return render(request,'home/info.html')
    else:
        return redirect('/')