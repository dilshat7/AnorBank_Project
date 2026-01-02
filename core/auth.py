class Auth:
    @staticmethod
    def login(api_client, email, password):
        payload = {"email": email, "password": password}
        return api_client.post("/login", payload)
