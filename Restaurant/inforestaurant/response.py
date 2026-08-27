class ResponseData:

    def __init__(self):
        self.status = None
        self.message = None
        self.trace_id = None
        self.user_id = None
        self.data = None
        self.error = None

    def convertToJSON(self):
        return {key: value for key, value in vars(self).items() if value is not None}
    