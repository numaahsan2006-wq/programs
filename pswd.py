from PyPDF2 import PdfReader,PdfWriter
from datetime import datetime
fname = "Numa"
lname = "Ahsan"
fullname= (fname + lname).upper()
print(fullname[:4])
DOB = "12-10-2006"
password = "NA2006"
read_file=PdfReader("testencryption.pdf")
#to reaad every page
writer = PdfWriter()
for i in range(len(read_file.pages)):
    page = read_file.pages[i]
    writer.add_page(page)
    
dob1 = datetime.strptime(DOB,"%d-%m-%Y")
dob_year = dob1.year
print(dob_year)
password = fullname[:4]+ str(dob_year)
writer.encrypt(password)


with open("encryptedFile.pdf","wb") as myFile:
    writer.write(myFile)