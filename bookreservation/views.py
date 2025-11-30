from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from bookreservation.models import Studentdetails, Bookdetails, Reservation
from django.db.models import Avg, Count
from django.core.paginator import Paginator

# Create your views here.


@login_required
def dashboard(request):
    
    #Total number of enrolled students
    total_students = Studentdetails.objects.count()

    #Average GPA
    avg_gpa = Studentdetails.objects.aggregate(Avg('gpa'))['gpa__avg']
    if avg_gpa:
        avg_gpa = round(float(avg_gpa), 2)

    #Students by different class year
    year_counts = Studentdetails.objects.values('year').annotate(total=Count('year'))

    context = {'total_students': total_students, 'avg_gpa': avg_gpa, 'year_counts': year_counts,}
    
    return render(request, "bookreservation/dashboard_final.html", context)
    #return HttpResponse("Dashboard placeholder")
    
@login_required
def students(request):
    
    #Get all students (sorted by 'studentid')
    all_students = Studentdetails.objects.all().order_by('studentid')

    #Only 10 students per page
    paginator = Paginator(all_students, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {'page_obj': page_obj}

    return render(request, "bookreservation/students_final.html", context)


@login_required
def books(request):
    
    #Get all books (sorted by '-numberoftimescheckedout')
    all_books = Bookdetails.objects.all().order_by('-numberoftimescheckedout')

    #10 books per page
    paginator = Paginator(all_books, 10)  # 10 books per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {'page_obj': page_obj}

    return render(request, "bookreservation/books_final.html", context)


@login_required
def reserve(request):
    
    #Load all students for the dropdown menu (sorted by the 'firstname')
    students = Studentdetails.objects.all().order_by('firstname')
    
    #Load only the books that are currently available (not checked out) sorted by the 'bookname'
    available_books = Bookdetails.objects.filter(currentlycheckedout="No").order_by('bookname')

    context = {'students': students, 'available_books': available_books,}
    
    return render(request, "bookreservation/reserve_final.html", context)


@login_required
def reserve_book(request):
    
    #Using AJAX for the reserve button
    if request.method == "POST":
        student_id = request.POST.get("student_id")
        book_id = request.POST.get("book_id")

        #Looking up the selected students and books in the database
        student = Studentdetails.objects.get(studentid=student_id)
        book = Bookdetails.objects.get(bookid=book_id)

        #Rule 1: the book can't be checked out already
        if book.currentlycheckedout == "Yes":
            return HttpResponse("Error: Book is already checked out.")

        #Rule 2: a student can't have more than 4 books at once
        student_active_count = Reservation.objects.filter(student=student).count()
        if student_active_count >= 4:
            return HttpResponse("Error: This student already has 4 books checked out.")

        #creating the reservation record
        Reservation.objects.create(student=student, book=book)

        #update the book as checked out and increase the number of times by 1
        book.currentlycheckedout = "Yes"
        book.numberoftimescheckedout += 1
        book.save()
        
        #success message
        return HttpResponse("Success: Book reserved successfully!")

    #error message
    return HttpResponse("Error: Invalid request.")


