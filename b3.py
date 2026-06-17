"""
1. Abstract Base Class (ABC)
- Champion là lớp trừu tượng kế thừa từ ABC.
- Không cho phép khởi tạo trực tiếp Champion().
- Bắt buộc các lớp con phải cài đặt
  calculate_skill_damage().

2. Inheritance
- Warrior và Mage kế thừa Champion.
- Tái sử dụng các thuộc tính:
    champion_id
    name
    base_hp
    base_atk

3. Polymorphism
- Mỗi lớp con có cách tính sát thương riêng.

Warrior:
damage = base_atk * 2 + shield_bonus

Mage:
damage = base_atk * ability_power

- Khi gọi:

champion.calculate_skill_damage()

Python tự động gọi đúng phiên bản của
Warrior hoặc Mage.

4. Operator Overloading

__add__()
Cho phép:

champ1 + champ2

để cộng chiến lực.

Ví dụ:

garen + lux

=> garen.get_combat_power()
 + lux.get_combat_power()

__gt__()

Cho phép:

champ1 > champ2

để so sánh chiến lực.

Ví dụ:

if garen > lux:
    print("Garen mạnh hơn")

5. Edge Cases

- Không cho phép khởi tạo Champion().
- HP hoặc ATK <= 0 => tự động gán 100.
- Trùng mã tướng => từ chối thêm.
- Mã tướng không tồn tại => thông báo lỗi,
  không làm chương trình bị crash.

Sơ đồ class
                ABC
                 │
            Champion
                 │
        ┌────────┴────────┐
        │                 │
     Warrior           Mage
"""
from abc import ABC, abstractmethod


class Champion(ABC):
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = 100 if base_hp <= 0 else base_hp
        self.base_atk = 100 if base_atk <= 0 else base_atk

    @abstractmethod
    def calculate_skill_damage(self):
        pass

    def get_combat_power(self):
        return self.base_hp + (
            self.calculate_skill_damage() * 1.5
        )

    def __add__(self, other):
        if isinstance(other, Champion):
            return (
                self.get_combat_power()
                + other.get_combat_power()
            )

        if isinstance(other, (int, float)):
            return self.get_combat_power() + other

        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Champion):
            return (
                self.get_combat_power()
                > other.get_combat_power()
            )

        return NotImplemented


class Warrior(Champion):
    def __init__(
            self,
            champion_id,
            name,
            base_hp,
            base_atk,
            shield_bonus):

        super().__init__(
            champion_id,
            name,
            base_hp,
            base_atk
        )

        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return (
            self.base_atk * 2
            + self.shield_bonus
        )


class Mage(Champion):
    def __init__(
            self,
            champion_id,
            name,
            base_hp,
            base_atk,
            ability_power):

        super().__init__(
            champion_id,
            name,
            base_hp,
            base_atk
        )

        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return (
            self.base_atk
            * self.ability_power
        )


class ChampionManager:
    def __init__(self):
        self.champion_pool = [
            Warrior(
                "WAR01",
                "Rikkei Knight",
                1200,
                300,
                150
            ),
            Warrior(
                "WAR02",
                "Steel Guardian",
                1500,
                250,
                200
            ),
            Mage(
                "MAG01",
                "Rikkei Wizard",
                800,
                500,
                2.0
            )
        ]

    def find_champion(self, champion_id):
        for champion in self.champion_pool:
            if champion.champion_id == champion_id:
                return champion

        return None

    def display_champions(self):
        print("\n--- DANH SÁCH QUÂN CỜ ---")

        for champion in self.champion_pool:

            champion_type = type(
                champion
            ).__name__

            if isinstance(champion, Warrior):
                special = (
                    f"Armor: "
                    f"{champion.shield_bonus}"
                )

            else:
                special = (
                    f"AP: "
                    f"{champion.ability_power}"
                )

            print(
                f"{champion.champion_id:<8}"
                f"{champion.name:<20}"
                f"{champion_type:<10}"
                f"{special:<15}"
                f"{champion.get_combat_power():.0f}"
            )

    def add_champion(self):
        choice = input(
            "Chọn hệ "
            "(1-Warrior, 2-Mage): "
        )

        champion_id = input(
            "Nhập mã tướng: "
        ).upper()

        if self.find_champion(champion_id):
            print("Mã tướng đã tồn tại!")
            return

        name = input(
            "Nhập tên tướng: "
        )

        try:
            hp = int(
                input("Nhập HP: ")
            )

            atk = int(
                input("Nhập ATK: ")
            )

        except ValueError:
            print(
                "HP hoặc ATK không hợp lệ!"
            )
            return

        if choice == "1":

            try:
                armor = int(
                    input(
                        "Nhập Armor: "
                    )
                )

            except ValueError:
                print(
                    "Armor không hợp lệ!"
                )
                return

            champion = Warrior(
                champion_id,
                name,
                hp,
                atk,
                armor
            )

        elif choice == "2":

            try:
                ap = float(
                    input(
                        "Nhập Ability Power: "
                    )
                )

            except ValueError:
                print(
                    "Ability Power không hợp lệ!"
                )
                return

            champion = Mage(
                champion_id,
                name,
                hp,
                atk,
                ap
            )

        else:
            print("Lựa chọn không hợp lệ!")
            return

        self.champion_pool.append(
            champion
        )
        print(
            f"Thêm tướng thành công!"
            f"\nMã: {champion_id}"
            f" | Tên: {name}"
            f" | Chiến lực: "
            f"{champion.get_combat_power():.0f}"
        )
    def compare_champions(self):
        id1 = input(
            "Nhập mã tướng 1: "
        ).upper()

        id2 = input(
            "Nhập mã tướng 2: "
        ).upper()

        champ1 = self.find_champion(id1)
        champ2 = self.find_champion(id2)

        if not champ1:
            print(
                f"Mã tướng {id1} "
                f"không hợp lệ!"
            )
            return

        if not champ2:
            print(
                f"Mã tướng {id2} "
                f"không hợp lệ!"
            )
            return

        if champ1 > champ2:
            stronger = champ1
            weaker = champ2
        else:
            stronger = champ2
            weaker = champ1

        print(
            f"{stronger.champion_id}"
            f" - {stronger.name}"
            f" mạnh hơn "
            f"{weaker.champion_id}"
            f" - {weaker.name}"
        )

    def calculate_team_power(self):
        ids = input(
            "Nhập danh sách mã "
            "(cách nhau dấu phẩy): "
        )

        id_list = [
            item.strip().upper()
            for item in ids.split(",")
        ]

        total_power = 0
        print("\nDanh sách đội hình:")

        for champion_id in id_list:

            champion = self.find_champion(
                champion_id
            )

            if champion is None:
                print(
                    f"Mã tướng "
                    f"{champion_id}"
                    f" không hợp lệ,"
                    f" bỏ qua!"
                )
                continue

            print(
                f"{champion.champion_id}"
                f" - {champion.name}"
                f" | Chiến lực: "
                f"{champion.get_combat_power():.0f}"
            )

            total_power += champion

        print(
            f"\nTổng chiến lực: "
            f"{total_power:.0f}"
        )


def main():
    manager = ChampionManager()

    while True:

        print("\n===== MENU =====")
        print("1. Hiển thị bể tướng")
        print("2. Thêm quân cờ")
        print("3. So sánh quân cờ")
        print("4. Tính chiến lực đội hình")
        print("5. Thoát")

        choice = input(
            "Chọn chức năng: "
        )

        if choice == "1":
            manager.display_champions()

        elif choice == "2":
            manager.add_champion()

        elif choice == "3":
            manager.compare_champions()

        elif choice == "4":
            manager.calculate_team_power()

        elif choice == "5":
            print(
                "Cảm ơn bạn đã sử dụng "
                "Rikkei RPG!"
            )
            break

        else:
            print(
                "Vui lòng chọn từ 1-5!"
            )
if __name__ == "__main__":
    main()

