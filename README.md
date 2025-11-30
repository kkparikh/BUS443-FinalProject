BUS 443 - Final Project (Book Reservation System)

For my final project for BUS 443, I developed a Book Reservation System using Django and PostgreSQL. 
The objective was to create a simple, easy-to-use, fully functional web-based system where users can 
sign in to view student and book information as well as reserve books according to some rules.

After logging in, you can proceed to the dashboard. It contains a summary, including the overall number 
of students, average GPA, and overall students by year. It also contains a bar graph that shows the number 
of students for each of the years.

The Students and Books lists provide data that is displayed through a system of tables, along with 
paginations to limit the data to a maximum of ten records. Students list contains columns for name, subject, 
year of study, and GPA. The Books list contains columns for title, author, status, and checkouts.

Then, we have the reservation page. This is where you get to choose a student and a book that is available. 
The reservation request is sent through AJAX. On the server’s side, two conditions need to be satisfied. 
It is not possible for a book to be checked out if it is already borrowed, and a person is allowed to reserve 
a maximum of four books. Then, a success message is displayed, else a corresponding error message.

These models include ‘Studentdetails’, ‘Bookdetails’, and ‘Reservation’ models. The student and book information 
is imported from the CSV file to PostgreSQL, and a new entry is created each time a reservation is made. All these 
models have now been added to the Django Admin for easy viewing and modification.

In summary, this project has contributed to my knowledge of Django's views and templates, models, authentication, 
AJAX, and Bootstrap. It satisfies all the requirements for a final project and offers a clean interface.