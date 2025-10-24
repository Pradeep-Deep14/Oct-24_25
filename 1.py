for i in range(3):
    x=i
def test():
    print(x)
test()

#Output:2
# The variable x is defined in the global scope within the for loop.
# After the loop completes, x retains the last value assigned to it, which is 2.