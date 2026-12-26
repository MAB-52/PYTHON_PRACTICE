while True:
    choice = input("Enter 'E' for encoding and 'D' for decoding and 'Q' to exit: ").strip().lower()
    if(choice == 'q'):
        break
    
    if(choice == 'e'):
        secret_code = input("Enter the string which you want to convert it into secret: ")

        if(len(secret_code) < 3):
            print(f"Your encoded string is : {secret_code[::-1]}")
        else:
            first_char = secret_code[0:1]
            new_code = secret_code.strip(first_char)
            new_code = new_code + first_char
            new_code = 'test' + new_code + 'new'
            print(new_code)
    
    if(choice == 'd'):
        decode = input("Enter the string which you want to decode: ")

        if(len(decode) < 3):
            print(f"Your encoded string is : {decode[::-1]}")
        else:
            middle = decode[3:-3]
            final_decode =  middle[-1] + middle[:-1]
            print(final_decode)




    
