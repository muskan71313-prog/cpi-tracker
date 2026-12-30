import streamlit as st
st.title("CPI TRACKER")
st.subheader(" Current Semester")
num_courses=st.number_input("Enter number of courses in current sem:", min_value=1, step=1)

gradesheet=[]
credit_list=[]
col1, col2, col3 = st.columns([3, 1, 1])
    
for i in range(num_courses):
    course=col1.text_input("Course name", key=f"course{i}")
    credit=col2.number_input("Credits",min_value=1,step=1,key=f"credit{i}")
    grade=col3.selectbox("Grade",["A*","A","B+","B","C+","C","D+","D","E","F"],key=f"grade{i}")
    credit_list.append(credit)
    gradesheet.append({"COURSE":course,"CREDIT":credit,"GRADE":grade})
POINTS_LIST=[]  
CREDIT_SUM=sum(credit_list)  
for i in gradesheet:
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
spi_col,credit_col=st.columns(2)
st.write("spi calculated is",POINTS_SUM/CREDIT_SUM)
spi_col.metric("SPI",round(POINTS_SUM/CREDIT_SUM,2))
credit_col.metric("TOTAL CREDITS",CREDIT_SUM)  


st.subheader(" Previous Semesters")
total_sem=st.number_input("HOW MANY SEM ARE COMPLETED ? (including this one)",min_value=1,step=1)

st.write("PLEASE ENTER ALL PREVIOUS SEM TOTAL CREDITS AND SPI(try not to enter rounded off spi for more accurate result)")
RECORD=[{"CREDIT":CREDIT_SUM, "SEM_SPI":POINTS_SUM/CREDIT_SUM}]
col1, col2 = st.columns([3, 2])
for i in range(total_sem-1):
     total_credit=col1.number_input("TOTAL CREDIT:",min_value=1,step=1,key=f"sem_credit{i}")
     spi_scored=col2.number_input("SPI SCORED:",min_value=0.0,max_value=10.0,step=0.01,key=f"spi{i}")
     RECORD.append({"CREDIT":total_credit,"SEM_SPI":spi_scored})
NUMERATOR=[]
DENOMINATOR=[]    
for i in RECORD:
     numerator=i["CREDIT"]*i["SEM_SPI"]
     NUMERATOR.append(float(numerator))
     DENOMINATOR.append(i["CREDIT"]) 
num=sum(NUMERATOR)
den=sum(DENOMINATOR)
st.metric("Cumulative CPI" ,round(num/den,2))

st.subheader("Still optimistic?")
target_col,credit_new_col=st.columns(2)
target=target_col.number_input("What CPI are you targeting after the coming sem ?",min_value=0.0,max_value=10.0,step=0.01,value=None)
credit_new=credit_new_col.number_input("What will the total credits of the coming sem ?",min_value=1,step=1)
DENOMINATOR.append(credit_new)
new_den=sum(DENOMINATOR)
if target is not None:
     spi_needed=float(((target*new_den)-num)/credit_new)
     if spi_needed >10:
          st.error(f"Not possible. you'll need a SPI of {spi_needed:.2f}")
     elif spi_needed <=0:
          st.success("Any SPI will keep you at or above this target")
     else:
          st.metric("SPI needed for next sem" ,spi_needed)










  