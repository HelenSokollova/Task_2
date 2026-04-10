import string
import random

def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string

#def clean_access_token_from_bearer(token):
    #return token.replace('Bearer ', '')
