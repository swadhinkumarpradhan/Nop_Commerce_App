import configparser


config=configparser.RawConfigParser()
config.read(".\\Configuration\\config.ini")

class ReadConfig:

    @staticmethod
    def getApplicationURl():
        return config.get('common info', 'Base_url')

    @staticmethod
    def useremail():
        return config.get('common info', 'username')

    @staticmethod
    def USerpass():
        return config.get('common info', 'password')