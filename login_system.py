info = {}

def name_check(name):
    if name in info:
        return "This name is already in use, try another one"
    else:
        return 'Name Accepted!'

def password_check(pass_word):
    if len(pass_word) < 8:
        return "Password is too short, try longer"
    
    symbols = "!.@.#.$.%.^.&.*.(.).\".+.-.{.}.?.:.;.'.[.].<.>".split('.')
    numbers = '1.2.3.4.5.6.7.8.9.0'.split('.')
    
    has_symbol = False
    has_number = False
    
    for symbol in symbols:
        if symbol in pass_word:
            has_symbol = True
            break
            
    for number in numbers:
        if number in pass_word:
            has_number = True
            break
            
    if has_symbol and has_number:
        return 'Password Accepted!'
    else:
        return "Your password must have at least one symbol and one number..."

def gmail_check(gmail):
    if not gmail.endswith('@gmail.com'):
        return 'Invalid Gmail! Must end with @gmail.com'
    
    for user in info:
        if info[user].get('gmail') == gmail:
            return 'This Gmail already has an account'
            
    return 'Gmail Accepted!'


print('-' * 16)
print('     Log In     ')            
print('-' * 16)

while True:
    name = input('Enter your name : ')
    result = name_check(name)
    if result == 'Name Accepted!':
        print(result)
        break
    else:
        print(result)

while True:
    pass_word = input('Enter your password (Must include 8 characters, One symbol and One number at least): ')
    res_pass = password_check(pass_word)
    if res_pass == 'Password Accepted!':
        print(res_pass)
        break
    else:
        print(res_pass)

while True:
    gmail = input('Enter your Gmail: ')
    res_gmail = gmail_check(gmail)
    if res_gmail == 'Gmail Accepted!':
        print(res_gmail)
        break
    else:
        print(res_gmail)


info[name] = {
    'password': pass_word,
    'gmail': gmail
}

print("\n🎉 Account created successfully!")
print("Database Content:", info)
