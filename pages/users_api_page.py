import requests

class UsersAPI:
    URL_BASE = "https://jsonplaceholder.typicode.com/"

    #función iniciadora del constructor
    def get_users(self):
        return requests.get(
            f"{self.URL_BASE}/users"
        )
    
    def get_one_user(self,user_id):
        return requests.get(
            f"{self.URL_BASE}/users/{user_id}"
        )

    def create_users(self, name, username, email):

        data = {
            "name": name,
            "username": username,
            "email": email
        }

        return requests.post(
            f"{self.URL_BASE}/users",
            json = data
        )
    