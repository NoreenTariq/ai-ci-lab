from locust import HttpUser, task
class perfUser(HttpUser):
    @task
    def home(self):
        self.client.get("/")