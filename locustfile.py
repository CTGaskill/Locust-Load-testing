"""
Locust Load Testing Template
============================
This file contains a template for load testing web applications using Locust.
Customize the URLs, endpoints, and test scenarios to match your application.
"""

from locust import HttpUser, task, between
from locust.exception import StopUser


class UserBehavior(HttpUser):
    """
    UserBehavior class defines the behavior of simulated users.
    Each task method represents an action a user might perform.
    """
    
    # Wait between 1 and 3 seconds between tasks (simulates user think time)
    wait_time = between(1, 3)
    
    # Base URL for your application (update this to match your target)
    host = "https://partner-lander-stg.clearoneadvantage.com/"
    
    def on_start(self):
        """
        Called when a simulated user starts.
        Use this for login, session setup, or initialization.
        """
        # Example: Login or set up session
        # response = self.client.post("/login", json={"username": "user", "password": "pass"})
        # self.token = response.json().get("token")
        pass
    
    def on_stop(self):
        """
        Called when a simulated user stops.
        Use this for cleanup, logout, etc.
        """
        # Example: Logout
        # self.client.post("/logout")
        pass
    
    @task(3)
    def get_homepage(self):
        """
        Task with weight 3 - will be executed 3 times more often than tasks with weight 1.
        Simulates users visiting the homepage.
        """
        with self.client.get("/", catch_response=True, name="Homepage") as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Expected 200, got {response.status_code}")
    
    @task(2)
    def get_about_page(self):
        """
        Task with weight 2 - medium frequency.
        Simulates users visiting the about page.
        """
        with self.client.get("nerdwallet/thankyou?id=019a1697-f08f-75c9-a349-d81714d1c0d1", catch_response=True, name="LEAD Page") as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Expected 200, got {response.status_code}")
    
    # @task(1)
    # def get_contact_page(self):
    #     """
    #     Task with weight 1 - lower frequency.
    #     Simulates users visiting the contact page.
    #     """
    #     with self.client.get("/contact", catch_response=True, name="Contact Page") as response:
    #         if response.status_code == 200:
    #             response.success()
    #         else:
    #             response.failure(f"Expected 200, got {response.status_code}")
    
    # @task(1)
    # def get_api_endpoint(self):
    #     """
    #     Example API endpoint test.
    #     Update the endpoint path to match your API structure.
    #     """
    #     headers = {
    #         "Accept": "application/json",
    #         # "Authorization": f"Bearer {self.token}",  # Uncomment if using auth
    #     }
        
    #     with self.client.get(
    #         "/api/v1/data",
    #         headers=headers,
    #         catch_response=True,
    #         name="API Endpoint"
    #     ) as response:
    #         if response.status_code == 200:
    #             # Optional: Validate response content
    #             try:
    #                 data = response.json()
    #                 if data:  # Add your validation logic here
    #                     response.success()
    #                 else:
    #                     response.failure("Empty response")
    #             except:
    #                 response.failure("Invalid JSON response")
    #         else:
    #             response.failure(f"Expected 200, got {response.status_code}")


# Example: Adding POST/PUT/DELETE requests
# Uncomment and customize these examples when needed:

# @task(1)
# def create_resource(self):
#     """
#     Example POST request to create a resource.
#     """
#     payload = {
#         "name": "Test Resource",
#         "description": "Created by load test"
#     }
#     headers = {
#         "Content-Type": "application/json",
#         # "Authorization": f"Bearer {self.token}",
#     }
#     
#     with self.client.post(
#         "/api/v1/resources",
#         json=payload,
#         headers=headers,
#         catch_response=True,
#         name="Create Resource"
#     ) as response:
#         if response.status_code in [200, 201]:
#             response.success()
#         else:
#             response.failure(f"Expected 200/201, got {response.status_code}")

# @task(1)
# def update_resource(self):
#     """
#     Example PUT request to update a resource.
#     """
#     resource_id = "123"  # Get from previous response or use test data
#     payload = {
#         "name": "Updated Resource",
#         "description": "Updated by load test"
#     }
#     
#     with self.client.put(
#         f"/api/v1/resources/{resource_id}",
#         json=payload,
#         catch_response=True,
#         name="Update Resource"
#     ) as response:
#         if response.status_code == 200:
#             response.success()
#         else:
#             response.failure(f"Expected 200, got {response.status_code}")

# @task(1)
# def delete_resource(self):
#     """
#     Example DELETE request to delete a resource.
#     """
#     resource_id = "123"  # Get from previous response or use test data
#     
#     with self.client.delete(
#         f"/api/v1/resources/{resource_id}",
#         catch_response=True,
#         name="Delete Resource"
#     ) as response:
#         if response.status_code in [200, 204]:
#             response.success()
#         else:
#             response.failure(f"Expected 200/204, got {response.status_code}")

