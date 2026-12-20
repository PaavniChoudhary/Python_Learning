def main():
    dollars = dollars_to_float(input("Enter the amount in dollars: "))
    percent = percent_to_float(input("Enter the percentage: "))
    tip = dollars*percent
    print(f"Leave ${tip:.2f}")
def dollars_to_float(d):
    d=d.replace("$","")
    return float(d) 
def percent_to_float(p):
    p=p.replace("%","")
    return float(p)/100
main()