def main():
    s=input("Enter the string with the emoticons: ")
    print(convert(s))
def convert(s):
    s=s.replace(":)","🙂")
    s=s.replace(":(","🙁")
    return s    
main()