# Task 1 - Bug hunt (10 points)
#
# The campus parking office classifies each stay by its total duration.
#   1 to 30 minutes    -> Quick
#   31 to 180 minutes  -> Standard
#   181 minutes or more -> Extended
#
# The program reads one positive whole number of minutes. It should print
# just one label. For example, 95 minutes should print Standard.
#
# Some parking stays receive the wrong label. Run the tests, find the
# mistake in the conditions and fix it. Explain the cause of the error
# in your commit message. This label does not affect the parking fee.

minutes = int(input())

if minutes <= 30:
    print("Quick")
elif minutes > 30:
    print("Standard")
else:
    print("Extended")
The error in this code is the minutes <=30 it should 1<=30 to print "quick" after if 
#The error in this code is the if minutes <=30 it should be 1<=30 to print"quick". after that the elif minutes should be 31<=180 it print "Standard" and else it will print "Extend".
#After that the elif minutes should be 31<=180 it print "Standard" and else it will print "Extend".
  # be 31<=180 it print "Standard" and else it will print "Extend".
