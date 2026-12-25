n=int(input("Enter the number of books : "))
data=[]
for i in range (n):
    book={}
    book["title"]=input("enter the title of the book : ")
    book["author"]=input("enter the name of the author of the book : ")
    book["copies"]=int(input("enter the number of copies of the book in the library : "))
    data.append(book)
#Printing book collection
print("--------LIBRARY COLLECTION--------")
for collection in data:
    print(f"Title: {collection["title"]}")
    print(f"Author: {collection["author"]}")
    print(f"Available copies: {collection["copies"]}")
    print()  
# Searching for a book
finding_book=input("Enter the title of the book you want to search for").lower()
is_found=False
for find in data:
    if find["title"].lower()==finding_book:
        desired_author=find["author"]
        desired_copies=find["copies"]
        is_found=True
        break
if is_found:
        print(f"YES! the desired book is prestent at the library.")
        print(f"The author of the book is {desired_author}")
        print(f"There are {desired_copies} copies available for this book")
else:
     print("SORRY! book not found")
# borrowing a book
borrow_book=input("Enter the title of the book you want to borrow").lower()
is_available=False
for search in data:
    if search["title"].lower()==borrow_book:
        present_copies=search["copies"]
        is_available=True
        break
if is_available:
        print(f"There are {present_copies} copies available for this book")
        if  present_copies > 0:
            print("SUCCESSFUL BORROWING!")
            search["copies"]-=1
            print(f"remaining copies : {search['copies']}")
        else:
            print("book is currently unavailable")
else:
     print("SORRY! book not found")
#finding out of stock books
print("-------- OUT OF STOCK BOOKS--------")
is_out_of_stock=False
for stock in data:
    if stock["copies"]==0:
         print(stock["title"])
         is_out_of_stock=True
if not is_out_of_stock:
     print("no book is out of stock")