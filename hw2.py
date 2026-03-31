from abc import ABC, abstractmethod


# Базовый абстрактный класс
class Character(ABC):
    """Базовый класс для всех персонажей"""
    
    def __init__(self, name, health):
        self.name = name
        self.health = health
    
    @abstractmethod
    def attack(self):
        """Абстрактный метод атаки - должен быть переопределен в подклассах"""
        pass
    
    def info(self):
        """Выводит информацию о персонаже"""
        print(f"Имя: {self.name}, Здоровье: {self.health}")
    
    def take_damage(self, damage):
        """Получить урон"""
        self.health -= damage
        print(f"{self.name} получил {damage} урона. Здоровье: {self.health}")
        if self.health <= 0:
            print(f"💀 {self.name} погиб!")
            return True  # Персонаж мертв
        return False


# Воин
class Warrior(Character):
    """Класс Воина с силой атаки"""
    
    def __init__(self, name, health, strength):
        super().__init__(name, health)
        self.strength = strength
    
    def attack(self):
        """Переопределенный метод атаки для Воина"""
        damage = self.strength
        print(f"⚔️ Воин {self.name} наносит удар мечом с силой {self.strength}")
        return damage


# Маг
class Mage(Character):
    """Класс Мага с маной"""
    
    def __init__(self, name, health, mana):
        super().__init__(name, health)
        self.mana = mana
    
    def attack(self):
        """Переопределенный метод атаки для Мага"""
        damage = self.mana // 2  # Урон равен половине маны
        print(f"✨ Маг {self.name} использует заклинание, тратя {self.mana} маны")
        self.mana = max(0, self.mana - 10)  # Уменьшаем ману
        return damage


# Лучник
class Archer(Character):
    """Класс Лучника со стрелами"""
    
    def __init__(self, name, health, arrows):
        super().__init__(name, health)
        self.arrows = arrows
    
    def attack(self):
        """Переопределенный метод атаки для Лучника"""
        if self.arrows > 0:
            damage = 15
            self.arrows -= 1
            print(f"🏹 Лучник {self.name} стреляет стрелой. Осталось стрел: {self.arrows}")
            return damage
        else:
            print(f"🏹 Лучник {self.name} не имеет стрел для атаки!")
            return 0


# ============ ПОЛИМОРФИЗМ ============
def main():
    print("=" * 50)
    print("ДЕМОНСТРАЦИЯ ПОЛИМОРФИЗМА")
    print("=" * 50)
    
    # Создаем персонажей
    warrior = Warrior("Артур", 100, 25)
    mage = Mage("Мерлин", 60, 50)
    archer = Archer("Робин", 80, 20)
    
    # Список персонажей
    characters = [warrior, mage, archer]
    
    print("\n📋 Информация о персонажах:")
    for char in characters:
        char.info()
    
    # Полиморфизм - каждый атакует по-своему
    print("\n⚔️  РАУНД АТАК:")
    for char in characters:
        char.attack()
    
    # ============ УСЛОЖНЕНИЕ: БОЙ ============
    print("\n" + "=" * 50)
    print("БОЕВАЯ СИСТЕМА")
    print("=" * 50)
    
    # Создаем новых персонажей для боя
    print("\n🎮 Начинается поединок!")
    attacker = Warrior("Ланселот", 120, 30)
    defender = Mage("Моргана", 80, 40)
    
    round_count = 1
    
    while attacker.health > 0 and defender.health > 0:
        print(f"\n--- РАУНД {round_count} ---")
        
        # Атака первого
        print(f"\n{attacker.name} атакует {defender.name}:")
        damage = attacker.attack()
        defender_dead = defender.take_damage(damage)
        
        if defender_dead:
            print(f"\n🏆 {attacker.name} повержен врага!")
            break
        
        # Атака второго
        print(f"\n{defender.name} контратакует {attacker.name}:")
        damage = defender.attack()
        attacker_dead = attacker.take_damage(damage)
        
        if attacker_dead:
            print(f"\n🏆 {defender.name} повержен врага!")
            break
        
        round_count += 1
    
    print("\n" + "=" * 50)
    print("Бой окончен!")
    print("=" * 50)


if __name__ == "__main__":
    main()
