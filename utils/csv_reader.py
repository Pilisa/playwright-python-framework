import csv


def load_users_from_csv():
    users = []

    with open("tests/test_data/users.csv", newline="") as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            users.append(
                (
                    row["username"],
                    row["password"],
                    row["should_login"] == "True"
                )
            )

    return users