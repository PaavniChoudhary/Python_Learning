expenses_no=int(input("enter the number of expenses: "))
expense_list=[]
for i in range(expenses_no):
    name=input("enter the name of the expense: ")
    amount=float(input("enter the amount of the expense: "))
    category=input("enter the category of the expense: ")
    expense={"name":name,"amount":amount,"category":category}
    expense_list.append(expense)
total_spending = 0
highest_amount=0
name_of_costliest_expense=""
for i in expense_list:
    total_spending+=i["amount"]
    if i["amount"]>highest_amount:
        highest_amount=i["amount"]
        name_of_costliest_expense=i["name"]
print("Total spending:",total_spending)
print("Costliest expense:",name_of_costliest_expense)
category_totals={}
for i in expense_list:
    category=i["category"]
    amount=i["amount"]
    if category in category_totals:
        category_totals[category]+=amount
    else:
        category_totals[category]=amount
print("Category totals:",category_totals)
found=False
for i in expense_list:
    if i["amount"]>500:
        print("The expense",i["name"],"amounting to",i["amount"],"is above 500.")
        found=True
if not found:
    print("No expense above 500.")        