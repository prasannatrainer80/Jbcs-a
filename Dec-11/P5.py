class Python:

    def course(self):
        print("Python Programming")


class Java:

    def course(self):
        print("Java Programming")


class DotNet:

    def course(self):
        print("C# and .NET Programming")


def training(obj):
    obj.course()


p = Python()
j = Java()
d = DotNet()

training(p)
training(j)
training(d)