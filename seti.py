def decimal_to_binary(decimal_number):
    if decimal_number >= 1:
        decimal_to_binary(decimal_number // 2)
    print(decimal_number % 2, end = '')
  


def binary_to_decimal(binary_digits):
    binary1 = binary_digits
    decimal, i, n = 0, 0, 0
    while(binary != 0):
        dec = binary % 10
        decimal = decimal + dec * pow(2, i)
        binary = binary//10
        i += 1
    print(decimal)


def decimal_to_base(r, base, n):
    index = 0; 
    while (n > 0):
        r+= reVal(n % base)
        n = int(n / base)
    r = r[::-1]
    return r


def base_to_decimal(str, original_base):
    llen = len(str)
    power = 1
    num = 0
    for i in range(llen - 1, -1, -1):
        if val(str[i]) >= original_base:
            print('Invalid Number')
            return -1
        num += val(str[i]) * power
        power = power * original_base
    return num


def digits_as_string(digits, base):
    




def convert_base(original_digits, original_base, destination_base):
    



