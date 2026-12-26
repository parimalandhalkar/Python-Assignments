
def checkChar(ch):
    vovels = ['a','e','i','o','u']
    if ch in vovels:
        print("Vowel")
    else:
        print("Not Vowel")


if __name__ == "__main__":
    ch = input("Enter a Character: ")
    checkChar(ch)