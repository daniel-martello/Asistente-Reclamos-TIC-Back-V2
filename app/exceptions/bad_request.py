class BadRequestException(Exception):
    def __init__(self, message):
        self.message = {'message': message}
        self.status_code = 400
        super().__init__(self.message, self.status_code)