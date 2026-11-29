# From the book Skygni 6. Stoddfrooi. Namingabok Foroya Skúlabókagrunnur 2010

# Chapter 11. P- tol

# i ti foroyska P-talinum eru 9 talstavir. Seks teir fremstu siga, nar io fólk eru
# fodd. 7. og 8. talstavur eru eitt raotal, og 9. talstavur er eitt eftirlitstal.
# P-talio er gjort á hendan hátt:
# • 1. og 2. talstavur siga, nar i mánaoinum folk eru fodd
# • 3. og 4. talstavur siga, i hverjum mánadi folk eru fodd
# • 5. og 6. talstavur siga, i hverjum ári folk eru fodd
# • 7. og 8. talstavur eru eitt ratal. Um 7. talstavur
# er 4 ella minni enn 4, eru fölk fodd i 1900-talinum.
# Er 7. talstavur 5 ella storri enn 5, eru folk fodd i
# 1800- ella 2000-talinum
# • 9. talstavur er eitt eftirlitstal. Konufólkini hava 150110-556!
# fingid makad eftirlitstal, og mannfólkini hava
# fingio stakt eftirlitstal
# Harafturat skulu oll P-tol luka eina treyt, og
# hon stendur niõanfyri.

#  3 ・ 2 • 7 ・ 6・ 5 ・ 4 * 3・ 2 • 1

# Allar hesar faldingarnar veroa lagdar saman, og 11 skal ganga upp i úrslitio. Gongur 11
# ikki upp i úrslitio, er talid ikki eitt P-tal.



# This script takes in a Date of birth, and gender and enumerates all possible p-numbers following the rule
# above.

# A valid P-number must satisfy the modulo 11 checksum:
# (3*d1 + 2*d2 + 7*d3 + 6*d4 + 5*d5 + 4*d6 + 3*d7 + 2*d8 + d9) % 11 == 0


from datetime import date


WEIGHTS = [3, 2, 7, 6, 5, 4, 3, 2, 1]


def validate_input(date_of_birth, gender):

    # Validate DOB format
    if not date_of_birth.isdigit() or len(date_of_birth) != 6:
        print("DOB must be 6 digits DDMMYY.")
        return False

    # Interpret century
    day = int(date_of_birth[:2])
    month = int(date_of_birth[2:4])
    year = int(date_of_birth[4:6])

    birth_year = 1900 + year if year > 20 else 2000 + year

    # Validate actual calendar date
    try:
        date(birth_year, month, day)
    except ValueError:
        print("Invalid date.")
        return False

    # Validate gender
    gender = gender.strip().lower()

    if gender not in ("m", "f"):
        print("Gender must be m or f.")
        return False

    return True

def validate_checksum(ptal):
    ptal = ptal.replace("-", "").replace(" ", "")

    if not ptal.isdigit() or len(ptal) != 9:
        return False

    digits = [int(x) for x in ptal]

    total = sum(
        digit * weight
        for digit, weight in zip(digits, WEIGHTS)
    )

    return total % 11 == 0

def search_pnumber(dob, gender):
    print("\n--- P-TAL SEARCH ---")

    if not validate_input(dob, gender):
        return False
    
    year = int(dob[4:6])

    is_1900s_birth = False
    
    # Search space is from 1921 to 2020
    if year > 20:
        is_1900s_birth = True
        
    gender = gender.strip().lower()
    is_female = (gender == "f")
  
    combinations = generate_three_digit_serial(is_1900s_birth, is_female)
   
    print(f"Testing {len(combinations)} combinations")

    # Testing all combinations and only print those that follow the rule
    for serial in combinations:
        demo_number = combine_dob_and_serial(dob, serial)
        checksum_valid = validate_checksum(demo_number)
        if(checksum_valid):
            print("Valid P-tal:", demo_number)

def combine_dob_and_serial(dob, serial):
    # Combine a 6-digit DOB with a 3-digit serial.

    dob = str(dob).replace("-", "").replace(" ", "")
    serial = str(serial)

    if not dob.isdigit() or len(dob) != 6:
        raise ValueError("DOB must contain exactly 6 digits.")

    if not serial.isdigit() or len(serial) != 3:
        raise ValueError("Serial must contain exactly 3 digits.")

    return dob + serial

# Generate 3 number serial, the last part of the p-number, based on following rules.
def generate_three_digit_serial(is_1900s_birth, is_female):
    first_digits = range(0, 5) if is_1900s_birth else range(5, 10)

    last_digits = range(0, 10, 2) if is_female else range(1, 10, 2)

    combinations = []

    for first in first_digits:
        for middle in range(10):
            for last in last_digits:
                combinations.append(f"{first}{middle}{last}")

    return combinations

if __name__ == "__main__":
    print("FAROESE P-TAL ENUMERATOR")
    dob = input("Enter Date of Birth DDMMYY: ")
    gender = input("Enter Gender: m / f: ")
    search_pnumber(dob, gender)
