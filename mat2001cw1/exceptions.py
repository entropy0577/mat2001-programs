class NonMatchingLengthError(Exception):
    """Exception raised when two numpy.ndarrays are not the same shape

    Attributes:
        ndarray1 -- one of the arrays that have caused the error
        ndarray2 -- the other array which caused the error
        message -- an explanation of the error
    """

    def __init__(self, ndarray1, ndarray2, message="The inputted ndarrays were not the same length"):
        self.ndarray1 = ndarray1
        self.ndarray2 = ndarray2
        self.message = message
        super().__init__(self.message)
