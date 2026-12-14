from locust import HttpUser, task, between


class BookingUser(HttpUser):

    wait_time = between(1, 2)

    @task
    def create_booking_v1(self):
        self.client.post(
            "/v1/bookings",
            json={
                "student_id": 101,
                "seat_id": 5
            }
        )

    @task
    def create_booking_v2(self):
        self.client.post(
            "/v2/bookings",
            json={
                "student_id": 102,
                "seat_id": 6
            }
        )