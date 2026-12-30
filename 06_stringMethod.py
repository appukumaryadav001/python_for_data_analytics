### Strig Methods (Very Importanat)

text1="    hello python learners   "

## Remove space
text= text1.strip()
# print("text :",text1)
# print("Remove Space :",text)



## Convert to capital letter
text2=text.upper()
# print("Capital Letters:",text2)
# print("default :",text)



## Covert to proper case 
text3=text.title()
# print (text)
# print(text3)

## Convert Lower case
text4=text2.lower()
# print(text4)
# print(text2)

## Replace

text5=text.replace("hello python learners","Hello World")
# print(text)
# print(text5)

## Count occurrencess of a letter of word

text6=text.count("l")
# print(text6)

## Check if text start with somethings

text7 = text.startswith("hello")
# print(text7)
# print(text)

## Check if only numbers are presents

mobile="45565"
# print(mobile.isnumeric())


msg = "Welcome to python Course"


## Split staring into list of word

words = msg.split()
# print(words)
# print(type(words))

joinedText = "_".join(words)
# print(joinedText)

# Find position of letter
# print("index of P:",msg.find("p"))


# Extract domain
email="appukumar@gmail.com"
domain=email[email.find("@")+1:]
# print(domain)



## Advanced Example : Clean price (Rmove Special Characters)
# Example : "Prince $3973" - "3973"

price_text="Price : $39383/-"

clean_price = price_text[price_text.find("$")+1:price_text.find("/")]
print(clean_price)