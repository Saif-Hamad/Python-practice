
# حساب عدد السعات 
total_seconds = int (input ("Enter the duration in  seconds: \n "))
hours =str( total_seconds //  3600)
minutes = str (total_seconds // 60 % 60)
seconds = str (total_seconds % 60) 
print ( " The duration is : "  + hours  +"  hours  "  + "and minutes  " + minutes + "  and seconds  " + seconds )
print()
print()
total_seconds  = int (input ("Enter the duration in seconds :\n"))
print (f" The duration is :  hours {total_seconds // 3600} , minutes {(total_seconds %3600) //60} , seconds {total_seconds % 60}")

