class DuplicateUser(Exception):
    pass


class UserStore:
    def __init__(self):
        self._users = {}

    def register(self, username):
        name = username.strip().lower()
        if not 3 <= len(name) <= 20:
            raise ValueError("username must be 3 to 20 characters")
        if name in self._users:
            raise DuplicateUser(name)
        self._users[name] = {"username": name}
        return self._users[name]

    def exists(self, username):
        return username.strip().lower() in self._users

    def list_usernames(self):
        return [u["username"] for u in self._users.values()]
