
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse
import json
import os

# Project settings
HOST = "127.0.0.1"
PORT = 5000

# Member data
members = {
    "username": "Member",
    "total_deposit": 0.00,
    "balance": 0.00,
    "active_package": None
}


class MembershipServer(BaseHTTPRequestHandler):

    def send_response_data(self, data, status=200):
        response = json.dumps(data).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()

        self.wfile.write(response)

    def do_GET(self):

        path = urlparse(self.path).path

        if path == "/api/member":

            self.send_response_data(members)

        else:

            self.send_response_data({
                "message": "DIAMINES AGENCIES server is running"
            })

    def do_POST(self):

        path = urlparse(self.path).path

        length = int(self.headers.get("Content-Length", 0))

        data = json.loads(
            self.rfile.read(length).decode("utf-8")
        )

        if path == "/api/username":

            members["username"] = data.get(
                "username", "Member"
            )

            self.send_response_data({
                "success": True,
                "username": members["username"]
            })

        elif path == "/api/deposit":

            amount = float(data.get("amount", 0))

            if amount <= 0:
                self.send_response_data({
                    "success": False,
                    "message": "Invalid amount"
                }, 400)
                return

            # This is a local testing deposit only.
            members["total_deposit"] += amount
            members["balance"] += amount

            self.send_response_data({
                "success": True,
                "total_deposit": members["total_deposit"],
                "balance": members["balance"]
            })

        elif path == "/api/activate":

            package = data.get("package")
            prices = {
                "Lion": 1000,
                "Tiger": 2500,
                "Cheeter": 3500,
                "Elephant": 5500
            }

            if package not in prices:
                self.send_response_data({
                    "success": False,
                    "message": "Invalid package"
                }, 400)
                return

            price = prices[package]

            if members["balance"] < price:
                self.send_response_data({
                    "success": False,
                    "message": "Insufficient account balance"
                }, 400)
                return

            if members["active_package"] is not None:
                self.send_response_data({
                    "success": False,
                    "message": "A package is already active"
                }, 400)
                return

            members["balance"] -= price
            members["active_package"] = package

            self.send_response_data({
                "success": True,
                "message": package + " package activated",
                "balance": members["balance"],
                "active_package": package
            })

        else:

            self.send_response_data({
                "success": False,
                "message": "Endpoint not found"
            }, 404)


# Start the server
if __name__ == "__main__":

    server = HTTPServer(
        (HOST, PORT),
        MembershipServer
    )

    print("DIAMINES AGENCIES SERVER RUNNING")
    print("Open http://127.0.0.1:5000/membership.html")

    # Serve the HTML file
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    class WebsiteServer(MembershipServer):

        def do_GET(self):

            path = urlparse(self.path).path

            if path == "/membership.html" or path == "/":

                try:
                    with open("membership.html", "rb") as file:
                        content = file.read()

                    self.send_response(200)
                    self.send_header(
                        "Content-Type",
                        "text/html; charset=utf-8"
                    )
                    self.send_header(
                        "Content-Length",
                        str(len(content))
                    )
                    self.end_headers()
                    self.wfile.write(content)

                except FileNotFoundError:
                    self.send_error(404, "HTML file not found")

            else:
                super().do_GET()

    server = HTTPServer((HOST, PORT), WebsiteServer)
    server.serve_forever()
