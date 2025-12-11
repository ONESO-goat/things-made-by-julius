from kivy.app import App 
from kivy.uix.recycleview import RecycleView


class rv(RecycleView):
    def _init_(self):
        super().__init__()
        content = ['hello', 'this is a string', 'another string']
        self.data = [{"text": item}:for item in content(20)]
class MyApp(App):
    def build(self):
        return RV()

MyApp().run()