#Import tabulate module:
from tabulate import tabulate

#import csv module:
import csv

#import image from PIL module:
from PIL import Image

#import matplotlib.pyplot module:
import matplotlib.pyplot as plt

#import DateTime module:
import datetime as dt

#import mysql.connector module:
import mysql.connector as mycon

#import rondom module:
import random

#connectivity
mydb = mycon.connect(host='localhost', user='root', password='Robotics')
mycursor=mydb.cursor()

#checking for connection
"""if mydb.is_connected():
    print('Connection success')"""

#creating new database 'Air_ticket':
"mycursor.execute('create database Nehu')"

#use database:
mycursor.execute('use Ind_Airticket')
#Display:
#Airways:
print('-'*80)
print('                   INDIAN AIRWAYS Ticket Reservation✈️')
print('-'*80)
#Airplane Image:
img=Image.open('IndAirplane.png')
img.show()

#ADMIN
#1) a_register():
def a_register():
    with open('admin_reg.csv',mode='a+',newline='') as f:
        write_csv=csv.writer(f,delimiter=',')
        emp_no=input('Enter your Email id: ')
        pswd1=input('Enter your password: ')
        pswd2=input('Please Re-type your password: ')
        if pswd1==pswd2:
            write_csv.writerow([emp_no,pswd1])
            print('-'*80)
            print('Registration successful!')
            print('-'*80)
            a_menu()
        else:
            print('Please try again!')
            a_register()

#2) a_login():
def a_login():
    for i in range(0,3):
        email=input('Enter your Email id: ')
        pswd=input('Enter your password: ')
        with open('admin_reg.csv',mode='r') as f:
            read_csv=csv.reader(f,delimiter=',')
            for row in read_csv:
                if row==([email,pswd]):
                    print('YOU ARE LOGGED IN!')
                    a_welcome()
                    a_menu()
                    return True
        print('\nPLEASE TRY AGAIN!')
        continue
        a_login()
        
#Welcome message for Admins:
def a_welcome():
    print('+  '*30)
    f1=open('wlcm_msg.txt','w+')
    line1= ("""\t\tWelcome to INDIAN AIRWAYS!🙏
\t\t\t~ Admin ~
\t\tPlease check the MENU to proceed..""")
    for i in line1:
        f1.writelines(i)
    f1.close()
    f1=open('wlcm_msg.txt','r+')
    r=f1.readlines()
    for e in r:
        print(e)
    f1.close()
    print('+  '*30)
    
#Admin menu:
def a_menu():
    a_welcome()
    print('1) View all the users\n2)Check number of passengers in flight\n3)Check passenger details\n4)View Table Structure\n5)Exit')
    amc=int(input('\nChoose to Enter details: '))
    if amc==1:
        v_users()
    elif amc==2:
        flight_ps()
    elif amc==3:
        check()
    elif amc==4:
        tb_str()
    elif amc==5:
        print('\nExited\nThankyou for visiting!😍')
        c_menu()
#view all the users:
def v_users():
    mycursor.execute('select * from passenger_details')
    vu=mycursor.fetchall()
    head=['Passport_no','user_id','Name','Nationality','Source','Destination','Gate','Seat number','Terminal','Date','Filght no']
    print(tabulate(vu, headers=head, tablefmt='tsv'))
    #continue
    print('\nDo you want to continue?')
    com_ch=input('Enter y/n: ')
    c=com_ch.lower()
    while True:
        if c=='y':
             a_menu()
        elif c=='n':
            print('\nExited\nThankyou for visiting!😍')
        c_menu()
        
#check number of passengers on a flight:
def flight_ps():
    fn=input('Enter flight no: ')
    q='select count(flight_no) from passenger_details where flight_no=%s'
    val=(fn,)
    mycursor.execute(q,val)
    data=mycursor.fetchall()
    print(tabulate(data,tablefmt='orgtbl'))
    #continue
    print('\nDo you want to continue?')
    com_ch=input('Enter y/n: ')
    c=com_ch.lower()
    while True:
        if c=='y':
            a_menu()
        elif c=='n':
            print('\nExited\nThankyou for visiting!😍')
        c_menu()
#check passenger details:
def check():
    pn=input('Enter passport no.: ')
    q='select * from passenger_details where passport_no=%s'
    val=(pn,)
    mycursor.execute(q,val)
    data=mycursor.fetchall()
    head=['Passport_no','user_id','Name','Nationality','Source','Destination','Gate','Seat number','Terminal','Date','Filght no']
    print(tabulate(data, headers=head, tablefmt='rst'))
    #continue
    print('\nDo you want to continue?')
    com_ch=input('Enter y/n: ')
    c=com_ch.lower()
    while True:
        if c=='y':
            a_menu()
        elif c=='n':
            print('\nExited\nThankyou for visiting!😍')

# Table Structures:
def tb_str():
    print("\n'1' for Class booking\n'2' for Class type\n'3' for Food_booking\n'4' for Food menu\n'5' for luggage\n'6' for Mode of Payment\n'7' for Passenger Details")
    tb_str_ch=int(input('Enter your choice: '))
    if tb_str_ch ==1:
        #class_booking   
        print('\n\tCLASS BOOKING')
        mycursor.execute('desc class_booking')
        tb=mycursor.fetchall()
        tabb1=tabulate(tb)
        print(tabb1)
    
    elif tb_str_ch ==2:
        #class type   
        print('\n\tCLASS TYPE')
        mycursor.execute('desc classtype')
        tb=mycursor.fetchall()
        tabb1=tabulate(tb)
        print(tabb1)
    
    elif tb_str_ch ==3:
        #food_booking   
        print('\n\tFOOD BOOKING')
        mycursor.execute('desc Food_BOOKING')
        tb=mycursor.fetchall()
        tabb1=tabulate(tb)
        print(tabb1)
    
    elif tb_str_ch ==4:
        #Food Menu 
        print('\n\tFOOD MENU')
        mycursor.execute('desc food_menu')
        tb=mycursor.fetchall()
        tabb1=tabulate(tb)
        print(tabb1)
    
    elif tb_str_ch ==5:
        #luggage  
        print('\n\tLUGGAGE')
        mycursor.execute('desc luggage')
        tb=mycursor.fetchall()
        tabb1=tabulate(tb)
        print(tabb1)
    
    elif tb_str_ch ==6:
        #mode of payment  
        print('\n\tMODE OF PAYMENT')
        mycursor.execute('desc MOP')
        tb=mycursor.fetchall()
        tabb1=tabulate(tb)
        print(tabb1)
    
    elif tb_str_ch ==7:
        #Passenger_details  
        print('\n\tPASSENGER DETAILS')
        mycursor.execute('desc passenger_details')
        tb=mycursor.fetchall()
        tabb1=tabulate(tb)
        print(tabb1)
    
    #continue
    print('\nDo you want to continue?')
    com_ch=input('Enter y/n: ')
    c=com_ch.lower()
    while True:
        if c=='y':
            a_menu()
        elif c=='n':
            print('\nExited\nThankyou for visiting!😍')
        c_menu()
    
#Display commands for admins;
#Register and login:
def a_rl():
    print('Do you already have an account?')
    re_ch=input('enter y/n: ')
    rc=re_ch.lower()
    if rc=='y':
        a_login()
    elif rc=='n':
        a_register()
        
#no of passengers from 
#USERS
#creating 'Passenger_Details' table:
"""mycursor.execute('create table passenger_details(Passport_no varchar(12) Primary key not null ,user_id int(6),Name varchar(25) ,Nationality varchar(25), From_Des varchar(25),To_Des varchar(25),gate Varchar(5),seat_num varchar(4),terminal int(1),date date,departure_airport varchar(30),arrival_airport varchar(30),Flight_no varchar(6)')
mycursor.close()"""

#creating 'food_menu' table
"""mycursor.execute('create table food_menu(sno int(2) Primary Key not null,Items_available varchar(25),price int(3))')
mycursor.close()"""

#creating 'luggage' table:
"""mycursor.execute('create table luggage(Passport_no varchar(12) Primary key not null, Total_wt int(2), Price int(2))')
mycursor.close()"""

#creating 'classtype' table:
"""mycursor.execute('create table classtype(Sno int(2) Primary Key not null,classtype varchar(25), price int(7))')
mycursor.close()"""

#create 'food_booking' table:
"""mycursor.execute('create table food_booking(Passport_no varchar(12),Name varchar(20),Item varchar(30),Price int(5))')
mycusor.close()"""
#create 'class_booking' table:
"""mycursor.execute('create table class_booking(Passport_no varchar(12) Primary Key not null,Name varchar(20),Classtype varchar(15),Price int(6))')
mycursor.close()"""

#create 'MOP' (mode of payment) table:-
"""mycursor.execute('create table MOP(Passport_no varchar(12) primary key not null, MOP varchar(25))')
mycursor.close()"""

#inserting values in 'food_menu':
"""mycursor.execute('insert into food_menu values(1,"Coffee",20),(2,"Tea",10),(3,"Vada Pav",15),(4,"Salad",12),(5,"Pasta",18),(6,"Dessert",15),(7,"Bread Roll",5),(8,"Snack Bar",10),(9,"Dry Fruits",12),(10,"Crackers",10)')
mydb.commit()
mycursor.close()"""

#inserting values in 'class_type' :
"""mycursor.execute('insert into classtype values(1,"First Class",120000),(2,"Business Class",82000),(3,"Economy Class",23000)')
mydb.commit()
mycursor.close()"""

#1. register():
def u_register():
    with open('users_reg.csv',mode='a+',newline='') as f:
        write_csv=csv.writer(f,delimiter=',')
        email=input('Enter your Email id: ')
        pswd1=input('Enter your password: ')
        pswd2=input('Please Re-type your password: ')
        if pswd1==pswd2:
            write_csv.writerow([email,pswd1])
            print('-'*80)
            print('Registration successful!')
            print('-'*80)
            u_welcome()
            u_menu()
        else:
            print('Please try again!')
            u_register()  

#2.login():
def u_login():
    for i in range(0,3):
        email=input('Enter your Email id: ')
        pswd=input('Enter your password: ')
        with open('users_reg.csv',mode='r') as f:
            read_csv=csv.reader(f,delimiter=',')
            for row in read_csv:
                if row==([email,pswd]):
                    print('YOU ARE LOGGED IN!')
                    u_welcome()
                    u_menu()
                    return True
        
        print('\nPLEASE TRY AGAIN!')
        continue
        u_login()

#passenger_details:
def psngr_dtls():
    print('\n\t\tPassenger details')
    Limit=int(input('\nEnter no. of passengers: '))
    for i in range(Limit):
        user_id=random.randint(1,9999999)
        mycursor.execute('select * from passenger_details')
        check=mycursor.fetchall()
        Name=input('Enter your Name: ')
        Passport_no= input('Enter Passport no.: ')
        Nationality=input('Enter Nationality: ')
        From_Des=input('Enter Source place: ')
        To_Des= input('Enter Destination: ')
        gate_no=input('Enter gate number: ')
        seat_num=input('Enter your seat number: ')
        terminal=int(input('Enter your terminal no. : '))
        t_date=input('Enter date of travel (yyyy-mm-dd) : ')
        do=str(dt.datetime.now().date())
        if t_date<do:
            print('INVALID DATE')
            print('USER NOT REGISTERED')
            print('PLEASE TRY AGAIN!')
            u_menu()
        else:
            flight_no=input('Enter your flight no: ')
            query1='insert into passenger_details values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)'
            val1=(Passport_no,user_id,Name, Nationality,From_Des,To_Des,gate_no,seat_num,terminal,t_date,flight_no)
            mycursor.execute(query1,val1)
            mydb.commit()
            q='select * from passenger_details where Passport_no=%s'
            v=(Passport_no,)
            mycursor.execute(q,v)
            data= mycursor.fetchall()
            print(tabulate(data,tablefmt='rst'))

#luggage details:
def luggage():
    print('\n\t\tLuggage Details')
    l_bill=0
    print('\nPlease fill in Luggage details:\nTotal weight allowed= 25kgs')
    pn= input('\nEnter your Passport Number: ')
    #if passport no exists:         
    mycursor.execute('select * from passenger_details')
    check=mycursor.fetchall()
    for i in check:
        if i[0]==pn:
            print('Limit: 15KG')
            twt=int(input('Enter total weight of your luggage: '))
            print('\n(Can charge only 3 kg extra!)')
            for i in range(0,16):
                if twt==i:
                    l_bill=i*550
            print('Luggage bill= ',l_bill)
            if twt>18:
                print('Limit weight exceeded!')
                print('Luggage weight above 18KG for an indiviual is not allowed!')
                l_bill=0
                print('Luggage bill= ',l_bill)
            if twt>15:
                print('\nCharged Rs.550 per extra weight')
                query2='insert into luggage values(%s,%s,%s)'
                val2=(pn,twt,l_bill)
                mycursor.execute(query2,val2)
                mydb.commit()
                print(mycursor.rowcount,'\nrecord inserted')
                q='select * from luggage where passport_no=%s'
                val=(pn,)
                mycursor.execute(q,val)
                data1=mycursor.fetchall()
                print(tabulate(data1,tablefmt='rst'))
                print('Luggage bill= ',l_bill)
                mydb.commit()
            if twt<15:
                query3='insert into luggage values(%s,%s,%s)'
                val3=(pn,twt,l_bill)
                mycursor.execute(query3,val3)
                mydb.commit()
                print(mycursor.rowcount,'\nrecord inserted')
                q='select * from luggage where passport_no=%s'
                val=(pn,)
                mycursor.execute(q,val)
                data1=mycursor.fetchall()
                print(tabulate(data1,tablefmt='rst'))
                print('Luggage bill= ',l_bill)
                mydb.commit()
                
#classtype view:
def class_type_view():
    print('\n\t\tClass type view')
    print('\nYou chose to View class type')
    q='select * from classtype'
    mycursor.execute(q)
    data=mycursor.fetchall()
    print(tabulate(data,tablefmt='rst'))
 
#class type booking
def clstyp_bkng():
    print('\n\t\tClass type booking')
    price=0
    pn=input('\nEnter Passport no: ')
    #if passport no exists:         
    mycursor.execute('select * from passenger_details')
    d1=mycursor.fetchall()
    for i in d1:
        if i[0]==pn:
            name=input('Enter your name: ')
            mycursor.execute('select * from passenger_details')
            check=mycursor.fetchall()
            for i in check:
                if i[0]==pn:
                    print("\nSelect to choose class type:\n'1' for First class\n'2' for Business class\n'3' for Economy class")
                    ct= int(input('Enter your choice: '))
                    if ct==1:
                        print("You have chosen 'First class'\n Price:120000")
                        price+=120000
                    elif ct==2:
                        print("You have chosen 'Business class'\n Price:82000")
                        price+=82000
                    elif ct==3:
                        print("You have chosen 'Economy class'\n Price:23000")
                        price+=23000
                    q='insert into class_booking values(%s,%s,%s,%s)'
                    v=(pn,name,ct,price)
                    mycursor.execute(q,v)
                    mydb.commit()
                    print(mycursor.rowcount,'\nrecord inserted')
                    q='select * from class_booking where passport_no=%s'
                    va=(pn,)
                    mycursor.execute(q,va)
                    dt=mycursor.fetchall()
                    print(tabulate(dt,tablefmt='rst'))

#food menu:
def food_menu():
    queryy= 'select * from food_menu'
    mycursor.execute(queryy)
    d1=mycursor.fetchall()
    print(tabulate(d1,tablefmt='rst'))
    #pie chart:
    l1=[]
    l2=[]
    mycursor.execute('select distinct items_available from food_menu')
    d1=mycursor.fetchall()
    mycursor.execute('select F.items_available, count(B.item) from food_menu F, food_booking B where F.sno=B.item group by F.items_available')
    d2=mycursor.fetchall()
    for i in d2:
        pop=i[1]
        l1.append(pop)
    for i in d1:
        fd_itm=i[0]
        l2.append(fd_itm)
    plt.pie(l1, labels=l2, autopct='%2.1f%%')
    print('Most ordered food')
    plt.show()
    food_bkng()

#food booking:
def food_bkng():
    Sum=0
    pn=input('\nEnter your Passport no: ')
    Name=input('Enter your name: ')
    mycursor.execute('select * from passenger_details')
    check=mycursor.fetchall()
    for i in check:
        if i[0]==pn:
            lim=int(input('Enter number of items you want to order on Board: '))
            for i in range(lim):
                order= int(input('\nEnter food item you want to order on Board: '))
                if order==1:
                    print('Coffee: Rs.20')
                    amt1=int(input('\nEnter total cups of Coffee: '))
                    Sum+=20*amt1
                elif order==2:
                    print('Tea: Rs.10')
                    amt2=int(input('\nEnter total amount of Tea: '))
                    Sum+=10*amt2
                elif order==3:
                    print('Vada Pav: Rs.15')
                    amt3=int(input('\nEnter total amount of Vada Pav: '))
                    Sum+=15*amt3
                elif order==4:
                    print('Salad: Rs.15')
                    amt4=int(input('\nEnter total packs of salad: '))
                    Sum+=15*amt4
                elif order==5:
                    print('Pasta: Rs.15')
                    amt5=int(input('\nEnter total dishes of Pasta: '))
                    Sum+=15*amt5
                elif order==6:
                    print('Dessert: Rs.15')
                    amt6=int(input('\nEnter total dishes of Dessert: '))
                    Sum+=15*amt6
                elif order==7:
                    print('Bread Roll: Rs.15')
                    amt7=int(input('\nEnter total amount of Bread Roll: '))
                    Sum+=15*amt7
                elif order==8:
                    print('Snack Bar: Rs.10')
                    amt8=int(input('\nEnter total packs of Snack Bar: '))
                    Sum+=10*amt8
                elif order==9:
                    print('Dry Fruits: Rs.12')
                    amt9=int(input('\nEnter total packs of dry fruits: '))
                    Sum+=12*amt9
                elif order==10:
                    print('Crackers: Rs.10')
                    amt10=int(input('\nEnter total packs of crackers: '))
                    Sum+=12*amt10
                print('\nTotal Food Bill = ',Sum)
                query='insert into food_booking values(%s,%s,%s,%s)'
                value=(pn,Name,order,Sum)
                mycursor.execute(query,value)
                mydb.commit()
                print(mycursor.rowcount,'\nrecord inserted')
                data3=mycursor.fetchall()
                print(tabulate(data3, headers='firstrow', tablefmt='rst'))
    #continue
    print('\nDo you want to continue?')
    com_ch=input('Enter y/n: ')
    c=com_ch.lower()
    while True:
        if c=='y':
            u_menu()
        elif c=='n':
            print('\nExited\nThankyou for visiting!😍')
        c_menu()

#choice for food booking
def choice():
    # food booking (optional):
    print('Do you want to book Food on board?')
    chf_1=input('Enter y/n: ')
    chf_1=chf_1.lower()
    if chf_1=='y':
        print('Below is the Food Menu:')
        food_menu()
    elif chf_1=='n':
        #continue
        print('\nDo you want to continue?')
        com_ch=input('Enter y/n: ')
        c=com_ch.lower()
        while True:
            if c=='y':
                u_menu()
            elif c=='n':
                print('\nExited\nThankyou for visiting!😍')
            c_menu()

#3. flight_bkng():
def flight_bkng():
    psngr_dtls()
    luggage()
    class_type_view()
    clstyp_bkng()
    choice()

#4.Payment:
def payment():
    pn=input('\nEnter your passport no: ')
    print('\nHow would you like to pay?')
    print("'1' for Credit card\n'2' for Debit Card\n'3' for Electronic cheque\n'4' for Other" )
    chp_1= int(input('\nEnter mode of Payment: '))
    if chp_1==1:
        qp1= "insert into MOP values(%s,'Credit Card')"
        val_p1=(pn,)
        mycursor.execute(qp1,val_p1)
        mydb.commit()
        q='select * from MOP where passport_no=%s'
        v=(pn,)
        mycursor.execute(q,v)
        p_data1= mycursor.fetchall()
        print(tabulate(p_data1))
    elif chp_1==2:
        qp2= "insert into MOP values(%s,'Debit Card')"
        val_p2=(pn,)
        mycursor.execute(qp2,val_p2)
        mydb.commit()
        q='select * from MOP where passport_no=%s'
        v=(pn,)
        mycursor.execute(q,v)
        p_data2= mycursor.fetchall()
        print(tabulate(p_data2))
    elif chp_1==3:
        qp3= "insert into MOP values(%s,'Electronic Cheque')"
        val_p3=(pn,)
        mycursor.execute(qp3,val_p3)
        mydb.commit()
        q='select * from MOP where passport_no=%s'
        v=(pn,)
        mycursor.execute(q,v)
        p_data3= mycursor.fetchall()
        print(tabulate(p_data3))
    elif chp_1==4:
        other= input('If other mode of payment then please specify: ')
        qp4= "insert into MOP values(%s,%s)"
        val_p4=(pn,other)
        mycursor.execute(qp4,val_p4)
        mydb.commit()
        q='select * from MOP where passport_no=%s'
        v=(pn,)
        mycursor.execute(q,v)
        p_data4= mycursor.fetchall()
        print(tabulate(p_data4))
    #continue
    print('\nDo you want to continue?')
    com_ch=input('Enter y/n: ')
    c=com_ch.lower()
    while True:
        if c=='y':
            u_menu()
        elif c=='n':
            print('\nExited')
        c_menu()

#5. flight_search:
def flight_search():
    q=int(input('\nEnter 1 to search your flight details: '))
    if q==1:
        def search():
            print('Search for your booking')
            choice1=input('Enter your name: ')
            pn= input('Enter your passport no.: ')
            mycursor.execute('select * from passenger_details')
            check=mycursor.fetchall()
            for i in check:
                if i[0]==pn:
                    #Passenger Details
                    s_query1= 'select * from passenger_details where passport_no=%s and name=%s'
                    s_value1=(pn,choice1)
                    mycursor.execute(s_query1,s_value1)
                    s_data1=mycursor.fetchall()
                    s_tab1=tabulate(s_data1)
                    print('\nPassenger Details')
                    print(s_tab1)
                
                    #Class Type Details
                    s_query2= 'select * from class_booking where passport_no=%s and name=%s'
                    s_value2=(pn,choice1)
                    mycursor.execute(s_query2,s_value2)
                    s_data2=mycursor.fetchall()
                    print('\nClass Type Details')
                    print(tabulate(s_data2))
                    
            
                    #Luggage Details
                    s_query3= 'select * from luggage where passport_no=%s'
                    s_value3=(pn,)
                    mycursor.execute(s_query3,s_value3)
                    s_data3=mycursor.fetchall()
                    s_tab3=tabulate(s_data3)
                    print('\nLuggage Details')
                    print(s_tab3)
                    
                    #food details
                    s_query4= 'select * from food_booking where passport_no=%s'
                    s_value4=(pn,)
                    mycursor.execute(s_query4,s_value4)
                    s_data4=mycursor.fetchall()
                    s_tab4=tabulate(s_data4)
                    print('\nFood Details')
                    print(s_tab4)
            
            #continue
            print('\nDo you want to continue?')
            com_ch=input('Enter y/n: ')
            c=com_ch.lower()
            while True:
                if c=='y':
                    u_menu()
                elif c=='n':
                    print('\nExited\nThankyou for visiting!😍')
                c_menu()
        search()
#view reservation:
def view():
    print('\n\tView Reservation')
    pn=input('\nEnter your passport number to view your reservation: ')
    
    print('\nPassenger Details')
    q1='select * from passenger_details where passport_no=%s'
    v1=(pn,)
    mycursor.execute(q1,v1)
    v_data1=mycursor.fetchall()
    v_tab1=tabulate(v_data1,tablefmt='rst')
    print(v_tab1)
        
    print('\nLuggage Details')
    q2='select * from  luggage where passport_no=%s'
    v2=(pn,)
    mycursor.execute(q2,v2)
    v_data2=mycursor.fetchall()
    v_tab2=tabulate(v_data2,tablefmt='rst')
    print(v_tab2)
        
    print('\nClass Booking ')
    q3='select * from class_booking  where passport_no=%s'
    v3=(pn,)
    mycursor.execute(q3,v3)
    v_data3=mycursor.fetchall()
    v_tab3=tabulate(v_data3,tablefmt='rst')
    print(v_tab3)
        
    print('\nFood Booking ')
    q4='select * from food_booking  where passport_no=%s'
    v4=(pn,)
    mycursor.execute(q4,v4)
    v_data4=mycursor.fetchall()
    v_tab4=tabulate(v_data4,tablefmt='rst')
    print(v_tab4)
    
    #continue
    print('\nDo you want to continue?')
    com_ch=input('Enter y/n: ')
    c=com_ch.lower()
    while True:
        if c=='y':
             u_menu()
        elif c=='n':
            print('\nExited\nThankyou for visiting!😍')
        c_menu()

#update:
def update():
    print("\nChoose to update:\n1' for Passenger Details\n'2' for Food Booking\n'3' for Luggage\n'4' for Class Type")
    up_ch = input('\nEnter your choice: ')
    for u in up_ch:
        #passenger_details
        if u=='1':
            print("\nSelect the column you want to update:\n'1' for Passport No.\n'2' for User ID\n'3' for Name\n'4' for Nationality\n'5' for Source\n'6' for Destination\n'7' for Gate no.\n'8' for Seat No.\n'9' for Terminal no.\n'10' for Date of Travel\n'11' for Flight no.")
            ps_ch=input('\nEnter the column you want to update: ')
            
            #Passport no
            if ps_ch=='1':
                user_id=int(input('\nEnter your user_id: '))
                mycursor.execute('select * from passenger_details')
                check=mycursor.fetchall()
                for i in check:
                    if i[1]== user_id:
                        pn=input('Update your passport no: ')
                        name=input('Enter your name: ')
                        que11='update passenger_details set passport_no=%s where user_id=%s'
                        val11=(pn,user_id)
                        mycursor.execute(que11,val11)
                        mydb.commit()
                        print('record updated')
                        
            #user id
            elif ps_ch=='2':
                pn=input('\nEnter your passport no: ')
                name=input('Enter your name: ')
                mycursor.execute('select * from passenger_details')
                check=mycursor.fetchall()
                for i in check:
                    if i[0]==pn:
                        user_id=int(input('Update you user_id: '))
                    for i in check:
                        if i[1]==user_id:
                            que12='update passenger_details set user_id=%s where passport_no=%s'
                            val12=(user_id,pn)
                            mycursor.execute(que12,val12)
                            mydb.commit()
                            print('record updated')
                        
            #name
            elif ps_ch=='3':
                pn=input('\nEnter your passport no: ')
                mycursor.execute('select * from passenger_details')
                check=mycursor.fetchall()
                for i in check:
                    if i[0]==pn:
                        name= input('Enter updated name: ')
                        que13='update passenger_details set name=%s where passport_no=%s'
                        val13=(name,pn)
                        mycursor.execute(que13,val13)
                        mydb.commit()
                        print('record updated')
                        
            #nationality
            elif ps_ch=='4':
                pn=input('\nEnter your passport no: ')
                mycursor.execute('select * from passenger_details')
                check=mycursor.fetchall()
                for i in check:
                    if i[0]==pn:
                        nationality=input('Update your nationality: ')
                        que14='update passenger_details set nationality=%s where passport_no=%s'
                        val14=(nationality,pn)
                        mycursor.execute(que14,val14)
                        mydb.commit()
                        print('record updated')
                        
            #from destination
            elif ps_ch=='5':
                pn=input('\nEnter your passport no: ')
                mycursor.execute('select * from passenger_details')
                check=mycursor.fetchall()
                for i in check:
                    if i[0]==pn:
                        fd=input('Update your FROM Destination: ')
                        que15='update passenger_details set from_des=%s where passport_no=%s'
                        val15=(fd,pn)
                        mycursor.execute(que15,val15)
                        mydb.commit()
                        print('record updated')
                        
            #to destination
            elif ps_ch=='6':
                pn=input('\nEnter your passport no: ')
                mycursor.execute('select * from passenger_details')
                check=mycursor.fetchall()
                for i in check:
                    if i[0]==pn:
                        td=input('Update your TO Destination: ')
                        que16='update passenger_details set to_des=%s where passport_no=%s'
                        val16=(td,pn)
                        mycursor.execute(que16,val16)
                        mydb.commit()
                        print('record updated')
                        
            #gate no.
            elif ps_ch=='7':
                pn=input('\nEnter your passport no: ')
                mycursor.execute('select * from passenger_details')
                check=mycursor.fetchall()
                for i in check:
                    if i[0]==pn:
                        gate=input('Update your gate no: ')
                        que17='update passenger_details set gate=%s where passport_no=%s'
                        val17=(gate,pn)
                        mycursor.execute(que17,val17)
                        mydb.commit()
                        print('record updated')
                        
            #seat num
            elif ps_ch=='8':
                pn=input('\nEnter your passport no: ')
                fn=input('Enter your flight no: ')
                mycursor.execute('select * from passenger_details')
                check=mycursor.fetchall()
                for i in check:
                    if i[0]==pn:
                        sn=input('Update your seat number: ')
                for i in check:
                    if i[10]==fn:
                        if  i[7]==sn:
                            print('\nSeat Reserved!')
                            print('Please book another💺')
                    elif i[10]== fn:
                        if i[7]!=sn:
                            que18='update passenger_details set seat_num=%s where passport_no=%s'
                            val18=(sn,pn)
                            mycursor.execute(que18,val18)
                            mydb.commit()
                            print('record updated')
                            
            #terminal
            elif ps_ch=='9':
                pn=input('\nEnter your passport no: ')
                mycursor.execute('select * from passenger_details')
                check=mycursor.fetchall()
                for i in check:
                    if i[0]==pn:
                        t=input('Update your Terminal number: ')
                        que18='update passenger_details set terminal=%s where passport_no=%s'
                        val18=(t,pn)
                        mycursor.execute(que18,val18)
                        mydb.commit()
                        print('record updated')
                        
             #date of travel
            elif ps_ch=='10':
                pn=input('\nEnter your passport no: ')
                mycursor.execute('select * from passenger_details')
                check=mycursor.fetchall()
                for i in check:
                    if i[0]==pn:
                        d=input('Update your date of travelling (yyyy-mm-dd): ')
                        que18='update passenger_details set date=%s where passport_no=%s'
                        val18=(d,pn)
                        mycursor.execute(que18,val18)
                        mydb.commit()
                        print('record updated')

            #Flight no.
            elif ps_ch=='11':
                pn=input('\nEnter your passport no: ')
                mycursor.execute('select * from passenger_details')
                check=mycursor.fetchall()
                for i in check:
                    if i[0]==pn:
                        f=input('Update your Flight Number: ')
                        que19='update passenger_details set flight_no=%s where passport_no=%s'
                        val19=(f,pn)
                        mycursor.execute(que19,val19)
                        mydb.commit()
                        print('record updated')
                    
        #food booking
        elif u=='2':
            fb_ch=input("\nEnter '1' to Update booked Food Item on Board: ")
            if fb_ch=='1':
                pn=input('Enter your passport no: ')
                mycursor.execute('select * from passenger_details')
                check=mycursor.fetchall()
                for i in check:
                    if i[0]==pn:
                        mycursor.execute('select * from food_menu')
                        data=mycursor.fetchall()
                        tab1=tabulate(data)
                        print(tab1)
                        itm=input('Update your food booking: ')
                        que21='update food_booking set item=%s where passport_no=%s'
                        val21=(itm,pn)
                        mycursor.execute(que21,val21)
                        mydb.commit()
                        que22='update food_booking set food_booking.price=(select food_menu.price from food_menu where food_menu.sno=food_booking.item)'
                        mycursor.execute(que22)
                        mydb.commit()
                           
                    
        #Luggage
        elif u=='3':
            g_ch=input("\nEnter '1' to Update luggage weight: ")
            if g_ch=='1':
                pn=input('Enter your passport no: ')
                mycursor.execute('select * from passenger_details')
                check=mycursor.fetchall()
                for i in check:
                    if i[0]==pn:
                        print('\nNOTE: charge per 1kg is 550INR')
                        wt=int(input('Update your luggage weight: '))
                        que23='update luggage set Total_wt=%s where passport_no=%s'
                        val23=(wt,pn)
                        mycursor.execute(que23,val23)
                        que244='update luggage set price=550*%s where passport_no=%s'
                        mycursor.execute(que244,val23)
                        mydb.commit()
                        
        #classtype
        elif u=='4':
            lg_ch=input("\nEnter '1'to Update Classtype:")
            if lg_ch=='1':
                pn=input('Enter your passport no: ')
                mycursor.execute('select * from passenger_details')
                check=mycursor.fetchall()
                for i in check:
                    if i[0]==pn:
                        mycursor.execute('select * from classtype')
                        data4=mycursor.fetchall()
                        print(tabulate(data4))
                        cls_typ=int(input('Update your classtype: '))
                        que24='update CLASS_BOOKING set classtype=%s where passport_no=%s'
                        val24=(cls_typ,pn)
                        mycursor.execute(que24,val24)
                        mydb.commit()
                        que24='Update class_booking set price=(select C.price from classtype C where C.SNO=CLASS_BOOKING.CLASSTYPE) where passport_No=%s'
                        val=(pn,)
                        mycursor.execute(que24,val)
                        mydb.commit()
                        print('record updated')
    #continue
    print('\nDo you want to continue?')
    com_ch=input('Enter y/n: ')
    c=com_ch.lower()
    while True:
        if c=='y':
            u_menu()
        elif c=='n':
            print('\nExited\nThankyou for visiting!😍')
        c_menu()

#Cancel reservation:
def can_reser():
    print('Cancel Reservation')
    pn=input('Enter your passport no. : ')
    mycursor.execute('select * from passenger_details')
    check=mycursor.fetchall()
    for i in check:
            if i[0]==pn:
                #deletion confirmation:
                print('\nAre you sure you want to delete this record?')
                cnfrm=input('Enter y/n: ')
                if cnfrm=='y':
                    #passenger
                    que1='delete from passenger_details where passport_no=%s'
                    val1=(pn,)
                    mycursor.execute(que1,val1)
                    mydb.commit()
                    
                    #food booking
                    que2='delete from food_booking where passport_no=%s'
                    val2=(pn,)
                    mycursor.execute(que2,val2)
                    
                    #luggage
                    que3='delete from luggage where passport_no=%s'
                    val3=(pn,)
                    mycursor.execute(que3,val3)
                    
                    #classbooking
                    que4='delete from class_booking where passport_no=%s'
                    val4=(pn,)
                    mycursor.execute(que4,val4)
                    
                    #MOP
                    que5='delete from MOP where passport_no=%s'
                    val5=(pn,)
                    mycursor.execute(que5,val5)
                    
                    #message
                    print('Dear Cutomer your reservation is successfully cancelled!')
                elif cnfrm=='n':
                    #continue
                    print('\nDo you want to continue?')
                    com_ch=input('Enter y/n: ')
                    c=com_ch.lower()
                    while True:
                        if c=='y':
                             u_menu()
                        elif c=='n':
                            print('\nExited\nThankyou for visiting!😍')
                            c_menu()
    #continue
    print('\nDo you want to continue?')
    com_ch=input('Enter y/n: ')
    c=com_ch.lower()
    while True:
        if c=='y':
             u_menu()
        elif c=='n':
            print('\nExited\nThankyou for visiting!😍')
            c_menu()

#Delete records from particular column:
def delete():
    print('\n Choose information to delete: ')
    print("\n'1' for Passenger Details,\n'2' for Food Booking\n'3' for Luggage\n'4' for Class Type")
    del_ch=int(input('\nEnter your choice: '))
    
    #psngr dtls
    if del_ch==1:
        pn=input('Enter passport_no of the record which you want to delete: ')
        mycursor.execute('select * from passenger_details')
        check=mycursor.fetchall()
        for i in check:
            if i[0]==pn:
                print('\nAre you sure you want to delete this record?')
                cnfrm=input('Enter y/n: ')
                if cnfrm=='y':
                    que1='delete from passenger_details where passport_no=%s'
                    val1=(pn,)
                    mycursor.execute(que1,val1)
                    mydb.commit()
                    data=mycursor.fetchall()
                    tab1=tabulate(data)
                    print(tab1)
                    print('Record Deleted Successfully!')
                elif cnfrm=='n':
                    #continue
                    print('\nDo you want to continue?')
                    com_ch=input('Enter y/n: ')
                    c=com_ch.lower()
                    while True:
                        if c=='y':
                             u_menu()
                        elif c=='n':
                            print('\nExited\nThankyou for visiting!😍')
                            c_menu()
                
     #fd bkng
            elif del_ch==2:
                pn=input('Enter passport_no of the record which you want to delete: ')
                mycursor.execute('select * from food_booking')
                check=mycursor.fetchall()
                for i in check:
                     if i[0]==pn:
                         print('\nAre you sure you want to delete this record?')
                         cnfrm=input('Enter y/n: ')
                         if cnfrm=='y':
                             que2='delete from food_booking where passport_no=%s'
                             val2=(pn,)
                             mycursor.execute(que2,val2)
                             mydb.commit()
                             data=mycursor.fetchall()
                             tab1=tabulate(data)
                             print(tab1)
                             print('Record Deleted Successfully!')
                         elif cnfrm=='n':
                             #continue
                             print('\nDo you want to continue?')
                             com_ch=input('Enter y/n: ')
                             c=com_ch.lower()
                             while True:
                                 if c=='y':
                                      u_menu()
                                 elif c=='n':
                                     print('\nExited\nThankyou for visiting!😍')
                                     c_menu()
                            
    #luggage
    elif del_ch==3:
        pn=input('Enter passport_no of the record which you want to delete: ')
        mycursor.execute('select * from luggage')
        check=mycursor.fetchall()
        for i in check:
            if i[0]==pn:
                print('\nAre you sure you want to delete this record?')
                cnfrm=input('Enter y/n: ')
                if cnfrm=='y':
                    que3='delete from luggage where passport_no=%s'
                    val3=(pn,)
                    mycursor.execute(que3,val3)
                    mydb.commit()
                    data=mycursor.fetchall()
                    tab1=tabulate(data)
                    print(tab1)
                    print('Record Deleted Successfully!')
                elif cnfrm=='n':
                    #continue
                    print('\nDo you want to continue?')
                    com_ch=input('Enter y/n: ')
                    c=com_ch.lower()
                    while True:
                        if c=='y':
                            u_menu()
                        elif c=='n':
                            print('\nExited\nThankyou for visiting!😍')
                            c_menu()    
    #cls bkng
    elif del_ch==4:
        print('\n choose data you want to delete')
        pn=input('Enter passport_no from the record which you want to delete: ')
        mycursor.execute('select * from passenger_details')
        check=mycursor.fetchall()
        for i in check:
            if i[0]==pn:
                print('\nAre you sure you want to delete this record?')
                cnfrm=input('Enter y/n: ')
                if cnfrm=='y':
                    que1='delete from class_booking where passport_no=%s'
                    val1=(pn,)
                    mycursor.execute(que1,val1)
                    mydb.commit()
                    data=mycursor.fetchall()
                    tab1=tabulate(data)
                    print(tab1)
                    print('Record Deleted Successfully!')
                elif cnfrm=='n':
                    #continue
                    print('\nDo you want to continue?')
                    com_ch=input('Enter y/n: ')
                    c=com_ch.lower()
                    while True:
                        if c=='y':
                            u_menu()
                        elif c=='n':
                            print('\nExited\nThankyou for visiting!😍')
                            c_menu()  
    #continue
    print('\nDo you want to continue?')
    com_ch=input('Enter y/n: ')
    c=com_ch.lower()
    while True:
        if c=='y':
             u_menu()
        elif c=='n':
            print('\nExited\nThankyou for visiting!😍')
        break

#5. Reservation management:
def rsrvtion_mng():
     print("\n'1' for View\n'2' for Update\n'3' for Cancel reservation\n'4' for Delete a record")
     chr_1=int(input('Enter your choice: '))
     if chr_1==1:
         view()
     elif chr_1==2:
         update()
     elif chr_1==3:
         can_reser()
     elif chr_1==4:
         delete()    

#6. ticket_amt():
def ticket_amt():
    pn= input('Enter Passport number: ')
    #cls bkng
    tq1='select price from class_booking where passport_no=%s'
    vq1=(pn,)
    mycursor.execute(tq1,vq1)
    dq1=mycursor.fetchall()
    for i in dq1:
        print('Class booking')
        print(i[0])
    #luggage
    tq2='select price from LUGGAGE where passport_no=%s'
    vq2=(pn,)
    mycursor.execute(tq2,vq2)
    dq2=mycursor.fetchall()
    for z in dq2:
        print('Luggage')
        print(z[0])
    #fd bkng
    tq3='select price from FOOD_BOOKING where passport_no=%s'
    vq3=(pn,)
    mycursor.execute(tq3,vq3)
    dq3=mycursor.fetchall()
    for f in dq3:
        print('Food Booking')
        print(f[0])
    print('\nTotal Ticket Price=',i[0]+z[0]+f[0])
            
    #continue
    print('\nDo you want to continue?')
    com_ch=input('Enter y/n: ')
    c=com_ch.lower()
    while True:
        if c=='y':
            c_menu()
        elif c=='n':
            print('\nExited\nThankyou for visiting!😍')
            break

#12. Welcome message for users:
def u_welcome():
    print('+  '*30)
    f1=open('wlcm_msgu.txt','w+')
    line1= ("""\t\tWelcome to INDIAN AIRWAYS!🙏
\t\t\t~ User ~
\t\tPlease check the MENU to proceed.""")
    for i in line1:
        f1.writelines(i)
    f1.close()
    f1=open('wlcm_msgu.txt','r+')
    r=f1.readlines()
    for e in r:
        print(e)
    f1.close()
    print('+  '*30)
    
#User menu():
def u_menu():
    u_welcome()
    print('\n1) Flight Booking\n2) Flight Search\n3) Payment\n4) Reservation management (view/update/cancel flight reservations/Delete (optional record))\n5) View total Ticket amount\n6) Exit')
    umc=int(input('Choose to Enter details: '))
    if umc==1:
        print('\n1) Passenger_details\n2) Luggage\n3) Classtype\n4) Food booking (optional)')
        flight_bkng()
    elif umc==2:
        print('1) Search your flight details')
        flight_search()
    elif umc==3:
        payment()
    elif umc==4:
        rsrvtion_mng()
    elif umc==5:
        ticket_amt()
    elif umc==6:
        print('\nExited\nThankyou for visiting!😍')
        c_menu()

#Register and Login menu for users:
def u_rl():
    print('Do you already have an account?')
    re_ch=input('enter y/n: ')
    rc=re_ch.lower()
    if rc=='y':
        u_login()
    elif rc=='n':
        u_register()
#common menu:
def c_menu():
    print('\nAre you an Admin or a User')
    ch=input('A/U: ')
    ch=ch.lower()
    if ch=='a':
        a_rl()
    elif ch=='u':
        u_rl()
c_menu()