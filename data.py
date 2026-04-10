from helpers import generate_random_string

existing_user = {
    "email": "ggggggggggggggggg@gmail.com",
    "password": "test",
    "name": "test"
    }

email_pass_name_uncorrect = [
    {
    "email": "",
    "password": "test12345",
    "name": "test"
},
    {
    "email": "ggggggggggggggggg@gmail.com",
    "password": "",
    "name": "test"
},
    {
    "email": "ggggggggggggggggg@gmail.com",
    "password": "test12345",
    "name": ""
}
]

message_user_exists = 'User already exists'

message_without_a_required_field = 'Email, password and name are required fields'

email_pass_uncorrect = [
    {
    "email": f'{generate_random_string(10)}@gmail.com',
    "password": "test"
},
    {
    "email": "ggggggggggggggggg@gmail.com",
    "password": generate_random_string(10)
},
    {
    "email": "",
    "password": "test"
},
{
    "email": "ggggggggggggggggg@gmail.com",
    "password": ""
}
]

message_login_user_with_incorrect_data = 'email or password are incorrect'

email_pass_update = [
    {
    "email": f'{generate_random_string(10)}@gmail.com'
},
    {
    "password": "test1"
},
    {
    "name": "test1"
}
]

message_update_user_without_authorization = 'You should be authorised'

order_data = [{
    "ingredients": ["61c0c5a71d1f82001bdaaa6c", "61c0c5a71d1f82001bdaaa75"]
},
{
    "ingredients": ["61c0c5a71d1f82001bdaaa6c"]
},
{
    "ingredients": ["61c0c5a71d1f82001bdaaa6c", "00c0c5a71d1f82001bdaaa75"]
},
{
    "ingredients": ["00c0c5a71d1f82001bdaaa6c", "61c0c5a71d1f82001bdaaa75"]
}]

order_data_incorrect = {
    "ingredients": ["00c0c5a71d1f82001bdaaa6c", "00c0c5a71d1f82001bdaaa75"]
}

message_order_with_incorrect_hashes = 'One or more ids provided are incorrect'

message_get_order_list_without_authorization = 'You should be authorised'

order = {
    "ingredients": ["61c0c5a71d1f82001bdaaa6c", "61c0c5a71d1f82001bdaaa75"]
}

