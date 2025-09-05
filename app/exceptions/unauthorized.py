class UnauthorizedException(Exception):
    def __init__(self, message="You are not authorized to access this resource"):
        self.message = {'message': message}
        self.status_code = 401
        super().__init__(self.message, self.status_code)