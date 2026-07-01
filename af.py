try:
    result = 10/0
except:
    print("hi there@")


class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed


class Cat:
    def __init__(self, name, color):
        self.name = name
        self.color = color
    

jerry = Dog(name = "Jerry", breed = "labrador")

print(jerry.name)


class APIConfig:
    def __init__(self, api_key, model = "gpt-3.5-turbo", max_tokens = 100):
        self.api_key = api_key
        self.model = model
        self.max_tokens = max_tokens
        self.base_url = "https://api.openai.com/v1"


dev_config = APIConfig("sky-dev-key", max_tokens = 50)

prod_config = APIConfig(api_key = "sky-prod-key", model = "gpt-4", max_tokens = 1000)

print(dev_config.model)
print(prod_config.model)
print(prod_config.max_tokens)


class DataValidator:
    def __init__(self):
        self.errors = []
    
    def validate_email(self, email):
        if "@" not in email:
            self.errors.append(f"Invalid email: {email}")
            return False
        return True
    
    def validate_age(self, age):
        if age < 0 or age > 120:
            self.errors.append(f"Invalid age: {age}")
            return False
        return True
    def get_errors(self):
        return self.errors

validator = DataValidator()

validator.validate_email(email = "bad-email")
validator.validate_age(age = 200)

validator.validate_email("another-bad-email")

validator.validate_age(150)

print(validator.get_errors())