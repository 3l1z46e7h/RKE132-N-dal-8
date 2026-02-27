from read_from_file import read_data
from fight import calculate_hit

hero = read_data("data/heroes.txt")
villain = read_data("data/villains.txt")

hero_weapon = read_data("data/weapons.txt")
villain_weapon = read_data("data/weapons.txt")

print(hero)
print(villain)

hero_hit = calculate_hit(hero, hero_weapon)
villain_hit = calculate_hit(villain, villain_weapon)

print(f"{hero} uses {hero_weapon} and hits with power {hero_hit}.")
print(f"{villain} uses {villain_weapon} and hits with power {hero_hit}.")

if hero_hit > villain_hit:
    print(f"{hero} lives for another day!")
elif villain_hit > hero_hit:
    print(f"youre dead now.{villain} is going to eat you for dinner. ")
else: 
    print("it doesnt mean its over..") 
    