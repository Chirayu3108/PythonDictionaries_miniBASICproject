products = {}
task = ["1.add","2.remove","3.check","4.total cost","5.full list","6.exit"]



def addItem():
  newItem = input("Enter item name: ")
  itemPrice = input("Enter Price: ")
  products[newItem] = int(itemPrice)
  print(f"{newItem} has been added to the list")

def deleteItem():
  itemTOdelete = input("Enter item to be deleted: ")
  if itemTOdelete in products:
    del products[itemTOdelete]
    print(f"{itemTOdelete} has been removed")
  else:
    print("product not found")

def check():
  itemName = input("Enter item name: ")
  if itemName in products:
    print(f"{itemName} is in the list!")
  else:
    print("Item not found")

def total():
    print(f"Total = {sum(products.values())}")

def fullList():
  all = list(products.items())
  print(all)

def exitProgram():
  print("Exiting......")

for i in task:
  print(i)

while True:
  x = input("Enter task number: ")
  if x == '1':
    addItem()
  elif x == '2':
    deleteItem()
  elif x == '3':
    check()
  elif x == '4':
    total()
  elif x == '5':
    fullList()
  elif x == '6':
    exitProgram()
    break
  else:
    print("invalid input")




