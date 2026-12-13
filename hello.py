print(f"Namaste {Aditya}def check_imei(imei):
    imei = imei.strip()
        if len(imei) != 15 or not imei.isdigit():
                return False, "IMEI 15 digits ka number hona chahiye."

                    total = 0
                        for i, digit in enumerate(imei[:-1]):
                                num = int(digit)
                                        if i % 2 == 1:
                                                    num *= 2
                                                                if num > 9:
                                                                                num -= 9
                                                                                        total += num

                                                                                            check_digit = (10 - (total % 10)) % 10
                                                                                                is_valid = check_digit == int(imei[-1])
                                                                                                    return is_valid, f"TAC: {imei[:8]} | Serial: {imei[8:14]} | Check Digit: {imei[-1]}"


                                                                                                    imei_input = input("862757047846920")
                                                                                                    valid, details = check_imei(imei_input)

                                                                                                    print("Valid IMEI?:", valid)
                                                                                                    print(details)
                                                                                                    
