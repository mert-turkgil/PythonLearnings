MENU = {
    "espresso": {
        "ingredients": {"water": 50, "coffee": 18},
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {"water": 200, "milk": 150, "coffee": 24},
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {"water": 250, "milk": 100, "coffee": 24},
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

money = 0

def is_resource_sufficient(order_ingredients):
    """Malzemelerin yeterli olup olmadığını kontrol eder."""
    for item in order_ingredients:
        if order_ingredients[item] > resources[item]:
            print(f"Üzgünüz, yeterli {item} yok.")
            return False
    return True

def process_coins():
    """Girilen bozuk paraların toplam değerini hesaplar."""
    print("Lütfen bozuk para atın.") 
    total = int(input("Kaç tane çeyreklik (quarters - $0.25)?: ")) * 0.25
    total += int(input("Kaç tane onluk (dimes - $0.10)?: ")) * 0.10 
    total += int(input("Kaç tane beşlik (nickels - $0.05)?: ")) * 0.05 
    total += int(input("Kaç tane birlik (pennies - $0.01)?: ")) * 0.01 
    return total

def is_transaction_successful(money_received, drink_cost):
    """Ödemenin yeterli olup olmadığını kontrol eder."""
    if money_received >= drink_cost:
        change = round(money_received - drink_cost, 2)
        if change > 0:
            print(f"Buyurun, para üstünüz: ${change}")
        global money
        money += drink_cost 
        return True
    else:
        print("Üzgünüz, bu miktar yeterli değil. Paranız iade edildi.") 
        return False

def make_coffee(drink_name, order_ingredients):
    """Malzemeleri depodan düşer ve kahveyi hazırlar."""
    for item in order_ingredients:
        resources[item] -= order_ingredients[item] 
    print(f"İşte {drink_name} kahveniz. Afiyet olsun! ☕") 

is_on = True

while is_on:
    choice = input("Ne istersiniz? (espresso/latte/cappuccino): ").lower() 
    
    if choice == "off":
        is_on = False 
    elif choice == "report":
        print(f"Su: {resources['water']}ml") 
        print(f"Süt: {resources['milk']}ml") 
        print(f"Kahve: {resources['coffee']}g") 
        print(f"Para: ${money}") 
    elif choice in MENU:
        drink = MENU[choice]
        if is_resource_sufficient(drink["ingredients"]): 
            payment = process_coins() 
            if is_transaction_successful(payment, drink["cost"]): 
                make_coffee(choice, drink["ingredients"]) 
    else:
        print("Geçersiz seçim. Lütfen menüden bir içecek seçin.")