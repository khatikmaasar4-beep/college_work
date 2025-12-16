user_input = input("enter your username")
user_password = input("enter your user password")


class User:
    def __init__(self,username,password):
        self.username = username
        self.__password = password
    

    def get_password(self):
        return self.__password
    



class Auth(User):
    def __init__(self, username, password):
        super().__init__(username, password)
    

    def login(self,username,password):
        if self.username == user_input and password == user_password:
            return 'logged'
        
    def reg():
        pass


obj = Auth('maasar','maasar123')
print(obj.login(user_input,user_password))




