from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.uix.button import Button

class debtapp(App):
    def build(self):
        layout=BoxLayout(orientation="vertical")
        
        self.label=Label(text="OPTIMISTIC DEBT APP")
        self.name_input=TextInput(hint_text="Enter customer's name")
        self.money=TextInput(hint_text="Enter dabt amount")
        self.button=Button(text="SAVE CUSTOMER")
        self.label1=Label(text="The customer's name and debt will \n apper here")
        
        self.button.bind(on_press=self.add_customer)
        
        layout.add_widget(self.label)
        layout.add_widget(self.name_input)
        layout.add_widget(self.money)
        layout.add_widget(self.button)
        layout.add_widget(self.label1)
        return layout
        
        
    def add_customer(self, instance):
        name=self.name_input.text
        money=self.money.text
        self.label1.text=name + " = UGX " + money
debtapp().run()