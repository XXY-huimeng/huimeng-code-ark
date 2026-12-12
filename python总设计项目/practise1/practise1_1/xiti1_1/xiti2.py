def get_number(number=0):
    count=0
    while True:
        count+=1
        try:
            number=float(input('please input number!:'))
        except ValueError:
            if count == 5:
                print('不可理喻！！')
            elif count > 5 and count < 10:
                print('是数字呐！')
            elif count >= 10:
                print('该上哪玩去哪去，不跟你玩了！')
                break
            else:
                print('耳聋了？是数字！')
        else:
            return number
            break
get_number()
