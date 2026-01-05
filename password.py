import secrets # these secrets and string are used to generate automatic random password 
import string
print("WELCOME TO MERO STAY\n")
def hamro(password):
    err=[]
    if(len(password)<8):
            err.append("Password should be more than 8 letters .")
    if not any(i.isupper() for i in password):
            err.append("One Capital letter should be there in the password.")
    if not any(i.islower() for i in password ):
            err.append("One small letter should be there in the password.")
    if not any(i.isdigit() for i in password ):
            err.append("Atleast one digits  should be there in the password.")
    if not any( not i.isalnum() for i in password):
            err.append("One special letter should be there in the password.")
    if (err):
            print("Weak password !\n Follow below points :")
            for contain in err:
                print(contain)
    else:
            print("Strong password")
email=input("Enter you email:")
if(email==""):
    print("Email should be filled first")
else:
     choice=input(" Do you wants to Create your password youself or we will genterate it(TYPE ME/YOU)")
     if(choice.upper()=="ME"):
        password=input("Enter your password :")
        hamro(password)
     else:
        generated_password=''.join(secrets.choice(string.ascii_letters + string.digits +string.punctuation)
        for _ in range(12))
        print(f"Generated password:{generated_password}")
