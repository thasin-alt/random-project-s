bought_at= float(input("Enter the price of the item: ")) # Don't change this line
sold_at =float(input("Enter the selling price of the item: ")) # Don't change this
result = 0
if sold_at > bought_at: 
    result= sold_at - bought_at / bought_at * 100
    print(f"you made  {result}% profit")
elif sold_at < bought_at:
    result= bought_at - sold_at / bought_at * 100
    print(f"you lost {result}%of the price")