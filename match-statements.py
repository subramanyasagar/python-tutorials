'''
Python initially doesn't have switch statements and for enhanced capabilities
Starting from python 3.10 the match statements are introduced
They behave similar to a switch statements in other languages
'''

httpStatus=500
match httpStatus:
   case 400:
      print("BAD REQUEST")
   case 500:
      print("Internal Server Error")
   case _:
      print("Default Status Block")
