import random

Max_line = 3
Max_bet = 100
Min_bet = 1

Rows = 3
Cols = 3

symbol_count ={
    "A" : 2,
    "B" : 4,
    "c" : 6,
    "D" : 8,
}
symbol_value ={
    "A" : 5,
    "B" : 4,
    "c" : 3,
    "D" : 8,
}

def check_winnings(columns, lines, bet, values):
    winnings = 0
    winnings_lines = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            symbol_to_check = column[line]
            if symbol != symbol_to_check:
                break
        else:
            winnings += values[symbol] * bet
            winnings_lines.append(line + 1)

    return winnings , winnings_lines        

def get_slot_machine_spin( rows,cols,symbols):
    all_symbols = []
    for symbol , symbol_count in symbols.items():
        for _ in range(symbol_count):
            all_symbols.append(symbol)

    columns = []
    for _ in range(cols):
        column = []
        current_symbols = all_symbols[ : ]
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value) 
        
        columns.append(column)
    
    return columns 

def print_slot_machine(columns):  
   for row in range(len(columns[0])):
       for i, column in enumerate(columns):
           if i != len(columns) - 1:
               print(column[row], end="|")
           else:
               print(column[row], end="" ) 
       print()                        

def deposit():
    while True:
        amount = input("what would you like to deposit ? $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            else:
                print('amount must be greater than 0')
        else:
            print('print enter a number')

    return amount

def get_numers_of_line():
    while True:
        lines = input("Enter the number of lines to bet on (1-" + str(Max_line)+ ")? ")
        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= Max_line:
                break
            else:
                print('pls enter a valid line')
        else:
            print('print enter a number')

    return lines

def get_bet():
    while True:
        amount = input("what would you like to bet? $")
        if amount.isdigit():
            amount = int(amount)
            if Min_bet <= amount <= Max_bet:
                break
            else:
                print(f'amount must be between ${Min_bet} - ${Max_bet}.')
        else:
            print('print enter a number')

    return amount

def spin(balance):
     lines = get_numers_of_line()
     while True:
         bet = get_bet()
         total_bet = bet * lines

         if total_bet > balance:
             print(f'you cant bet more than your balance , your current balance is ${balance}')
         else:
            break
    
   
   
     print(f" You are betting ${bet} on {lines} lines. Total bet is equal to : ${total_bet}")
    
     slots = get_slot_machine_spin(Rows, Cols, symbol_count)
     print_slot_machine(slots)  
     winnings , winning_lines = check_winnings(slots , lines , bet, symbol_value)
     print(f"you won ${winnings}." )
     print(f' you won on lines:' , *winning_lines)
     return winnings  - total_bet



def main():
    balance = deposit()
    lines = get_numers_of_line()
    while True:
        print(f'current balance is ${balance}')
        answer = input("press enter to spin (q to quit)")
        if answer == "q":
          break
        balance += spin(balance )

    print(f" you left with ${balance}")   

main()