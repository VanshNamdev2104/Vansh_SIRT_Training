class Camera:
    def click_photos(self):
        print("photo clicked")
class Phone:
    def call(self):
        print("calling")
class SmartPhone(Camera,Phone):
    def browse(self):
        print("browsing")
s=SmartPhone()
s.click_photos()
s.call()
s.browse()