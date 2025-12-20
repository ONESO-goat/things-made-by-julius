import json
import os

THE = "the_users.json"


def save(data):
  with open(THE, 'w') as file:
    json.dump(data, file)



def load():
  
  try:
    with open(THE, 'r') as file:
      return json.load(file)
  except FileNotFoundError:
    return {}
