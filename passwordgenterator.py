import secrets
import string

# All method of options are stored in class so we can re-modife at one place
class Method:
    def mixed(distribute_ratio):
        letters = ''.join(secrets.choice(string.ascii_letters) for _ in range(distribute_ratio[0]))
        digits = ''.join(secrets.choice(string.digits) for _ in range(distribute_ratio[1]))
        special_chr = ''.join(secrets.choice(string.punctuation) for _ in range(distribute_ratio[2]))
        
        ratio_password = list(letters + str(digits) + special_chr)
        secrets.SystemRandom().shuffle(ratio_password)
        # password = ''.join(secrets.choice(string.ascii_letters + string.digits + string.punctuation) for _ in range(n))
        return ''.join(ratio_password)
    
    def number(self):
        password = ''.join(secrets.choice(string.digits) for _ in range(self.n))
        return password
    
    def alaphabet(self):
        password = ''.join(secrets.choice(string.ascii_letters) for _ in range(self.n))
        return password
    
    def distribute_ratio(total):
        # for coverting the ratio in integer and create a list of integers
        ratio = list(map(lambda x: int(x), input("Enter the ratio of password in order(Alphabet : Digit : Special Character): ").split(":")))

        # Step 1: Normalize ratio shares
        sum_ratio = sum(ratio)

        # create a list of fractional share of whatever the total
        scaled = [total * r / sum_ratio for r in ratio]
        
        # Step 2: Round each part of sacled for digit free integer
        rounded = [round(x) for x in scaled]
        
        # Step 3: Getting the value of exactly how much the differnce is, so we can adjust the rounded in oreder to meet the total
        diff = total - sum(rounded)
        
        # If sum is not equal to 0, adjust the largest fractional parts.
        if diff != 0:
            # Sort indices by fractional part size. so we can get the increment the value to meet total
            # here sorted is a in-built fuction which is used to create new sorted list instead of modifing.
            #      key is the way order or conditon for sorting
            #      reverse is used for reveersing the order of lisitng (asceding / deseceding),
            #      diff > 0 is alternate way to set true or false if yes then it will be true otherwise false
            frac_parts = sorted(range(len(scaled)), key=lambda i: scaled[i] - int(scaled[i]), 
                reverse=(diff > 0)
            )
            # :abs is the in-built func which always returns positive value
            for i in frac_parts[:abs(diff)]:
                rounded[i] += (1 if diff > 0 else -1)

        return Method.mixed(rounded)

    
    

# For display options
def display_option():
        print("#============= Password Generator =============#")
        print("Select Option from below: ")
        print("1. Mixed \n2. Only Number \n3. Only Alaphabet \n4. Exit.")


def passwordgenertor():
    while True:    
        try:
            display_option()
            choice = int(input("Enter your choice: "))

            if choice == 1:
                pass_len = int(input("Enter the length of password: "))
                if input("Wanna give the ratio for password (yes/no) : ").strip().lower() in ("yes", "y"):
                    print(Method.distribute_ratio(pass_len))
                else:
                    print(Method.mixed([pass_len, 0, 0]))
                break
            elif choice == 2:
                pass_len = int(input("Enter the length of password: "))
                print(Method.number(pass_len))
                break
            elif choice == 3:
                pass_len = int(input("Enter the length of password: "))
                print(Method.alaphabet(pass_len))
                break
            elif choice == 4:
                print('Exit.')
                break
            else:
                print("Please enter choice 1 to 4")

        except ValueError:
            print("Please enter valid option.")
        
    play_again = input("Want to generator again (yes/no): ").lower()
    if play_again in ["yes", "y"]:
        passwordgenertor()
    else:
        print("Thank you for using.")
        
passwordgenertor()




