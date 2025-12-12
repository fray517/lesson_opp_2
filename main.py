class User:
    def __init__(self, user_id: int, name: str, access_level: str = "user"):
        # "Приватные" атрибуты (инкапсуляция через name mangling)
        self.__id = user_id
        self.__name = name
        self.__access_level = access_level

    # ---------- Геттеры ----------
    def get_id(self) -> int:
        return self.__id

    def get_name(self) -> str:
        return self.__name

    def get_access_level(self) -> str:
        return self.__access_level

    # ---------- Сеттеры ----------
    def set_name(self, new_name: str) -> None:
        if not new_name:
            raise ValueError("Имя не может быть пустым")
        self.__name = new_name

    def set_access_level(self, new_level: str) -> None:
        # Для обычных сотрудников оставляем только уровень 'user'
        if new_level != "user":
            raise ValueError("Для обычного пользователя допустим только уровень 'user'")
        self.__access_level = new_level

    def __repr__(self) -> str:
        return f"User(id={self.__id}, name='{self.__name}', access='{self.__access_level}')"


class Admin(User):
    def __init__(self, user_id: int, name: str):
        # Администратор — тоже пользователь, но с уровнем доступа 'admin'
        super().__init__(user_id, name, access_level="admin")
        # Дополнительный атрибут, специфичный для администраторов
        self.__admin_level = "admin"

    # Геттер / сеттер для админского уровня
    def get_admin_level(self) -> str:
        return self.__admin_level

    def set_admin_level(self, level: str) -> None:
        if level != "admin":
            raise ValueError("Администратор должен иметь уровень 'admin'")
        self.__admin_level = level

    # Методы управления пользователями
    def add_user(self, users_list: list, user: User) -> None:
        """
        Добавляет пользователя в список, если его там ещё нет по ID.
        """
        for u in users_list:
            if u.get_id() == user.get_id():
                raise ValueError(f"Пользователь с ID {user.get_id()} уже существует")
        users_list.append(user)

    def remove_user(self, users_list: list, user_id: int) -> None:
        """
        Удаляет пользователя с указанным ID из списка.
        """
        for u in users_list:
            if u.get_id() == user_id:
                users_list.remove(u)
                return
        raise ValueError(f"Пользователь с ID {user_id} не найден")

    def __repr__(self) -> str:
        return f"Admin(id={self.get_id()}, name='{self.get_name()}', access='{self.get_access_level()}')"


# Пример использования

if __name__ == "__main__":
    # Список всех пользователей системы
    users = []

    # Создаем администратора
    admin = Admin(1, "Иван")

    # Создаем обычных пользователей
    user1 = User(2, "Алексей")
    user2 = User(3, "Мария")

    # Администратор добавляет пользователей в систему
    admin.add_user(users, user1)
    admin.add_user(users, user2)

    print("Пользователи после добавления:", users)

    # Администратор удаляет пользователя с ID 2
    admin.remove_user(users, 2)
    print("Пользователи после удаления:", users)
