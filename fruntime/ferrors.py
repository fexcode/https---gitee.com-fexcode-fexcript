class FTypError(Exception):
    def __init__(self, message):
        self.message = "类型错误: " + message

    def __str__(self):
        return self.message

    def __repr__(self):
        return self.message
