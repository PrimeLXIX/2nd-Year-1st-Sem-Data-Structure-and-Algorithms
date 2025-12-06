class translator:

    def deciToRoman(self, num):
        roman_dict = {
            1000: "M", 900: "CM", 500: "D", 400: "CD",
            100: "C", 90: "XC", 50: "L", 40: "XL",
            10: "X", 9: "IX", 5: "V", 4: "IV", 1: "I"
        }
        roman_num = ""
        for value in sorted(roman_dict.keys(), reverse=True):
            while num >= value:
                roman_num += roman_dict[value]
                num -= value
        return roman_num

    def romanToDeci(self, s):
        roman_dict = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000
        }
        
        total = 0
        prev = 0
        for char in reversed(s):
            val = roman_dict[char]
            if val < prev:
                total -= val
            else:
                total += val
            prev = val 
        return total

print(" *** Decimal to Roman ***")
num = int(input("Enter number to translate : "))

print(translator().deciToRoman(num))

print(translator().romanToDeci(translator().deciToRoman(num)))