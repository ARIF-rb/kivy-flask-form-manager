from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.screenmanager import ScreenManager, Screen
import requests

class HomeScreen(BoxLayout):
    def __init__(self, manager, **kwargs):
        super().__init__(orientation='vertical', padding=20, spacing=10, **kwargs)
        self.manager = manager
        self.add_widget(Label(text='Welcome to the App', font_size=24))
        self.guest_button = Button(text='Continue as Guest', size_hint=(1, 0.2))
        self.guest_button.bind(on_press=self.go_to_form)
        self.admin_button = Button(text='Login as Admin', size_hint=(1, 0.2))
        self.admin_button.bind(on_press=self.go_to_login)
        self.add_widget(self.guest_button)
        self.add_widget(self.admin_button)

    def go_to_form(self, instance):
        self.manager.current = 'form'

    def go_to_login(self, instance):
        self.manager.current = 'login'

class FormScreen(BoxLayout):
    def __init__(self, manager, **kwargs):
        super().__init__(orientation='vertical', padding=20, spacing=10, **kwargs)
        self.manager = manager
        self.add_widget(Label(text='Guest Form', font_size=20))
        self.name = TextInput(hint_text='Name')
        self.email = TextInput(hint_text='Email')
        self.message = TextInput(hint_text='Message', multiline=True)
        self.submit_button = Button(text='Submit')
        self.submit_button.bind(on_press=self.submit_data)
        self.back_button = Button(text='Back to Home')
        self.back_button.bind(on_press=self.go_back_home)
        
        self.add_widget(self.name)
        self.add_widget(self.email)
        self.add_widget(self.message)
        self.add_widget(self.submit_button)
        self.add_widget(self.back_button)

    def submit_data(self, instance):
        data = {'name': self.name.text, 'email': self.email.text, 'message': self.message.text}
        response = requests.post('http://127.0.0.1:5000/submit', json=data)
        if response.status_code == 200:
            print('Form submitted successfully')
        else:
            print('Form submission failed')
    
    def go_back_home(self, instance):
        self.manager.current = 'home'

class AdminScreen(BoxLayout):
    def __init__(self, manager, **kwargs):
        super().__init__(orientation='vertical', padding=20, spacing=10, **kwargs)
        self.manager = manager
        self.add_widget(Label(text='Admin Panel', font_size=20))
        self.view_button = Button(text='View Submissions')
        self.view_button.bind(on_press=self.view_submissions)
        self.download_button = Button(text='Download Guest Data')
        self.download_button.bind(on_press=self.download_data)
        self.back_button = Button(text='Back to Home')
        self.back_button.bind(on_press=self.go_back_home)
        self.add_widget(self.view_button)
        self.add_widget(self.download_button)
        self.add_widget(self.back_button)
    
    def view_submissions(self, instance):
        response = requests.get('http://127.0.0.1:5000/view')
        if response.status_code == 200:
            submissions = response.json()
            for sub in submissions:
                print(f"ID: {sub['id']}, Name: {sub['name']}, Email: {sub['email']}, Message: {sub['message']}")
        else:
            print('Failed to fetch submissions')
    
    def download_data(self, instance):
        response = requests.get('http://127.0.0.1:5000/export')
        if response.status_code == 200:
            with open('downloaded_data.csv', 'wb') as f:
                f.write(response.content)
            print('Data downloaded successfully')
        else:
            print('Failed to download data')
    
    def go_back_home(self, instance):
        self.manager.current = 'home'

class LoginScreen(BoxLayout):
    def __init__(self, manager, **kwargs):
        super().__init__(orientation='vertical', padding=20, spacing=10, **kwargs)
        self.manager = manager
        self.add_widget(Label(text='Admin Login', font_size=20))
        self.username = TextInput(hint_text='Username')
        self.password = TextInput(hint_text='Password', password=True)
        self.login_button = Button(text='Login')
        self.login_button.bind(on_press=self.login)
        self.back_button = Button(text='Back to Home')
        self.back_button.bind(on_press=self.go_back_home)
        
        self.add_widget(self.username)
        self.add_widget(self.password)
        self.add_widget(self.login_button)
        self.add_widget(self.back_button)

    def login(self, instance):
        data = {'username': self.username.text, 'password': self.password.text}
        response = requests.post('http://127.0.0.1:5000/login', json=data)
        if response.status_code == 200:
            role = response.json().get('role')
            if role == 'admin':
                print('Login Successful as Admin')
                self.manager.current = 'admin'
            else:
                print('Login Successful as Guest')
                self.manager.current = 'form'
        else:
            print('Login Failed')
    
    def go_back_home(self, instance):
        self.manager.current = 'home'

class MyApp(App):
    def build(self):
        sm = ScreenManager()
        home_screen = Screen(name='home')
        home_screen.add_widget(HomeScreen(sm))
        sm.add_widget(home_screen)

        form_screen = Screen(name='form')
        form_screen.add_widget(FormScreen(sm))
        sm.add_widget(form_screen)

        login_screen = Screen(name='login')
        login_screen.add_widget(LoginScreen(sm))
        sm.add_widget(login_screen)

        admin_screen = Screen(name='admin')
        admin_screen.add_widget(AdminScreen(sm))
        sm.add_widget(admin_screen)

        return sm

if __name__ == '__main__':
    MyApp().run()
