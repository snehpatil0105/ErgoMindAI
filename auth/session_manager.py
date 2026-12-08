class SessionManager:

    current_user = None

    # ==========================
    # START SESSION
    # ==========================

    @classmethod
    def start_session(

        cls,

        user_data
    ):

        cls.current_user = user_data

    # ==========================
    # END SESSION
    # ==========================

    @classmethod
    def end_session(cls):

        cls.current_user = None

    # ==========================
    # GET CURRENT USER
    # ==========================

    @classmethod
    def get_user(cls):

        return cls.current_user

    # ==========================
    # CHECK LOGIN
    # ==========================

    @classmethod
    def is_logged_in(cls):

        return cls.current_user is not None