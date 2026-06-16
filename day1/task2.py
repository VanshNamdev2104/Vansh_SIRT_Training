class teacher:
    def teach(self):
        print("teaching")
class principle:
    def manage_school(self):
        print("managing school")
class HeadTecher(principle,teacher):
    def take_assembly(self):
        print("taking assembly")
h=HeadTecher()
h.manage_school()
h.teach()
h.take_assembly()