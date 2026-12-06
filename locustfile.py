"""Scénario de test de charge Locust pour l'application FastAPI."""

from locust import HttpUser, between, task


class FastAPIUser(HttpUser):
    """Simule un utilisateur appelant les endpoints de l'API FastAPI."""

    wait_time = between(1, 2)

    @task(3)
    def get_root(self):
        """Teste la route racine GET /."""
        self.client.get("/")

    @task(2)
    def get_addition(self):
        """Teste l'addition GET /addition."""
        self.client.get("/addition", params={"a": 1, "b": 2})

    @task(2)
    def get_greeting(self):
        """Teste le message d'accueil GET /greeting."""
        self.client.get("/greeting", params={"name": "Etudiant"})

    @task(1)
    def post_multiply(self):
        """Teste la multiplication POST /multiply."""
        self.client.post("/multiply", params={"a": 3, "b": 4})
