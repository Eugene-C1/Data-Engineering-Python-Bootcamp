# global variable - created outside the function, can be accessed anywhere
# local variable - created inside the fucntion, can only be accessed inside the fuction
case_rule = 'n/a' # global variable

def clean_text(name):
    cleaned = name.strip()
    if case_rule == 'lower':
        cleaned = cleaned.lower()
    print('Raw:', name)
    print('Cleaned:', cleaned)


clean_text(' MariA  ')
print('The rule is:', case_rule)

