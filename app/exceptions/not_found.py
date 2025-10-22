class NotFoundException(Exception):
    def __init__(self, message):
        self.message = {'message': message}
        self.status_code = 404
        super().__init__(self.message, self.status_code)

class UnauthorizedShareException(Exception):
    def __init__(self, message):
        self.message = {'message': message}
        self.status_code = 403
        super().__init__(self.message, self.status_code)