import pyttsx3
import datetime
text_speech =  pyttsx3.init()
ans="Welcome to Deccan Charters"
text_speech.say(ans)
text_speech.runAndWait()
from fpdf import FPDF
def text_to_pdf(text, filename="bill.pdf"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    # Split the text into lines and write each line
    for line in text.split('\n'):
        pdf.cell(200, 10, txt=line, ln=True)

    pdf.output(filename)
    print(f"PDF generated: {filename}")

# Example bill text
details={
    "Name":"",
    "Age":0,
    "Gender":"",
    "Date": datetime.datetime.now(),
    "From":"",
    "TO":"",
    "Amount":'',
    "Amount_paid":'',
    "Balance_amount":''

}
details["Name"]=input("Enter your name: ")
details["Age"]=int(input("Enter your age: "))
details["Gender"]=input("Enter your gender: ")
print("1-Coimbatore to Chennai")
print("2-Coimbatore to Bangalore")
print("3-Chennai to Bangalore")
choice=int(input("Enter your choice: "))
while True:
    if choice==1:
        details["From"]="Coimbatore"
        details["TO"]="Chennai"
        details["Amount"]=2000
        print("Amount=2000")
        break
    elif choice==2:
        details["From"]="Coimbatore"
        details["TO"]="Bangalore"
        details["Amount"]=2500
        print("Amount=2500")
        break
    elif choice==3:
        details["From"]="Chennai"
        details["TO"]="Bangalore"
        details["Amount"]=1000
        print("Amount=1000")
        break
    else:
        print("Invalid Choice")
details["Amount_paid"]=int(input("Enter your payed amount: "))
details["Balance_amount"]=details["Amount"] - details["Amount_paid"]
print("Balance amount=",details["Balance_amount"])

text = f"Name : {details['Name']}\nAge : {details['Age']}\nDate : {details['Date']}\nFrom : {details['From']}\nTO : {details['TO']}\nAmount : {details['Amount']}\nPayed amount : {details['Amount_paid']}{" Done"}\nBalance amount : {details['Balance_amount']}{" Pay this amount soon as posible"}"
text_to_pdf(text)
