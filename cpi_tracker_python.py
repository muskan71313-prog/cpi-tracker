Gradesheet=[]
CREDIT_LIST=[]
num_courses=int(input("Enter number of courses: "))
for i in range(num_courses):
    course=input("course name?")
    credit,grade=input("ENTER YOUR COURSES' CREDIT AND THE GRADE RECEIVED(eg. 9 B+)").upper().split()
    CREDIT_LIST.append(int(credit))
    Gradesheet.append({"COURSE":course,"CREDIT":int(credit) ,"GRADE":grade})
POINTS_LIST=[]  
CREDIT_SUM=sum(CREDIT_LIST)  
for i in Gradesheet:
    if i["GRADE"] in ("A*","A"):
        POINTS= 10*i["CREDIT"]
        POINTS_LIST.append(POINTS)
    elif i["GRADE"]=="B+":
         POINTS= 9*i["CREDIT"] 
         POINTS_LIST.append(POINTS)
    elif i["GRADE"]=="B":
         POINTS= 8*i["CREDIT"]
         POINTS_LIST.append(POINTS)
    elif i["GRADE"]=="C+":
         POINTS= 7*i["CREDIT"]
         POINTS_LIST.append(POINTS)
    elif i["GRADE"]=="C":
          POINTS= 6*i["CREDIT"]
          POINTS_LIST.append(POINTS)
    elif i["GRADE"]=="D+":
          POINTS= 5*i["CREDIT"]
          POINTS_LIST.append(POINTS)
    elif i["GRADE"]=="D":
          POINTS= 4*i["CREDIT"]
          POINTS_LIST.append(POINTS)
    elif i["GRADE"] in ("E","F"):
          POINTS= 0*i["CREDIT"]
          POINTS_LIST.append(POINTS)
    else:
         raise SystemExit("INVALID GRADE ENTERED: TRY AGAIN ")      
POINTS_SUM=sum(POINTS_LIST) 
print(f" spi : {round(POINTS_SUM/CREDIT_SUM,2)} and total credits: {CREDIT_SUM}")
total_sem=int(input("HOW MANY SEM ARE COMPLETED ? (including this one)"))
print("PLEASE ENTER ALL PREVIOUS SEM TOTAL CREDITS AND SPI")
RECORD=[{"CREDIT":CREDIT_SUM, "SEM_SPI":POINTS_SUM/CREDIT_SUM}]
for i in range(total_sem-1):
     total_credit=int(input("TOTAL CREDIT:"))
     spi_scored=float(input("SPI SCORED:"))
     RECORD.append({"CREDIT":total_credit,"SEM_SPI":spi_scored})
NUMERATOR=[]
DENOMINATOR=[]    
for i in RECORD:
     numerator=i["CREDIT"]*i["SEM_SPI"]
     NUMERATOR.append(float(numerator))
     DENOMINATOR.append(i["CREDIT"]) 
num=sum(NUMERATOR)
den=sum(DENOMINATOR)
print(f"Cumulative cpi is {round(num/den,2)}")


  