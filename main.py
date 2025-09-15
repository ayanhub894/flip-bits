def num_bit_flip(x, y): 
    count = 0 
    while x > 0 or y > 0: 
        new_x = x & 1 
        new_y = y & 1 
        if new_x != new_y: 
            count += 1 

        x = x >> 1 
        y = y >> 1 

    return count 

x = int(input("Enter first number: "))  
y = int(input("Enter second number: ")) 
print("Number of bits to be flipped in order to be same: ", num_bit_flip(x, y))