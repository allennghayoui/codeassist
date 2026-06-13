class Lecture:

    def __init__(self, lecture_id: int, name: str, lecture_slides_uri: str):

        self._lecture_id = lecture_id
        self._name = name
        self._lecture_slides_uri = lecture_slides_uri


    @property
    def lecture_id(self) -> int:
        return self._lecture_id


    @property
    def name(self) -> str:
        return self._name
    @name.setter
    def name(self, new_name: str):
        self._name = new_name


    @property
    def lecture_slides_uri(self) -> str:
        return self._lecture_slides_uri
    @lecture_slides_uri.setter
    def lecture_slides_uri(self, new_lecture_slides_uri: str):
        self._lecture_slides_uri = new_lecture_slides_uri


    def __hash__(self):
        return hash((self._lecture_id, self._name, self._lecture_slides_uri))
