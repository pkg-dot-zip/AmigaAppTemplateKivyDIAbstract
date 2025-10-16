from app.IKivyHandler import IKivyHandler

class KivyHandler(IKivyHandler):
    def get_kivy_app(self):
        from kivy.app import App
        return App.get_running_app()