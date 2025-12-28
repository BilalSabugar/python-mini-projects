v = ['a','e','i','o','u','A','E','I','O','U']
i = str(input("Enter a character: "))

match v:
    case _ if i in v:
        print(i, "is a vowel")
    case _:
        print(i, "is not a vowel")