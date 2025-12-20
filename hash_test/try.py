from hashTest import save, load
from werkzeug.security import generate_password_hash, check_password_hash

def sign():
  users = load()
  while True:
    user = input("user: ")
    password = input("password: ")
    user_password = generate_password_hash(password)

    users[user] = {
      "password": user_password
      }
    
    print(user_password)
    save(users)
    break


def log():
  users = load()
  while True:
    user = input("user: ")
    if user in users:
      while True:

        password = input("password: ")
        mine  = users[user]["password"]
        print(check_password_hash(mine, password))
        break


def main():
  while True:
    print("Press 1 or 2")
    inpu = input("1 or 2: ")

    if inpu == "1":
      return sign()
    if inpu == "2":
      return log()

if __name__ == "__main__":
  main()