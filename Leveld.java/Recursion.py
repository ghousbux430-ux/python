# def count(num):
#     if num == 6:
#         return

#     print(num)

#     count(num+1)

# count(1)


# Function for sum of naural umbers 

def total(num):
    if num == 0:
        return 0

    return num+total(num - 1)

print(total(5))



