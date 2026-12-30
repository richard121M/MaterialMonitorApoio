base = int(input())
tarefas = int(input())
nivel = input()

bonus = 0.0
if ( tarefas >= 10 and nivel=="dificil" ):
    bonus = 0.25
elif ( tarefas >= 5 and nivel=="medio" ):
    bonus = 0.15
elif ( base > 100 or tarefas >= 5 ):
    bonus = 0.1
elif ( nivel == "facil" and tarefas < 5):
    bonus = 0.05

total = base + base*bonus

print("Base:",base)
print(f"Bonus: {int(bonus*100)}%")
print(f"Total: {total:.2f}")