from tkinter.constants import CENTER
from Constants import SIZE
class Chip:
    def __init__(self, canvas,  x, y, number, size=SIZE):
        self.__x = x
        self.__y = y
        self.__num = number
        self.__size = size
        self.__canvas = canvas
        self.__create()
        self.__hitbox = Hitbox(self.__x, self.__y, self.__size-1, self.__size-1)
        self.__taken = False

    def __create(self):
        self.__rectangle_id = self.__canvas.create_rectangle(self.__x, self.__y, 
                                                             self.__x+self.__size, self.__y+self.__size, fill='grey')
        self.__number_id = self.__canvas.create_text(self.__x + self.__size//2, self.__y + self.__size//2, 
                                                     text=self.__num,  font="Arial 20", anchor=CENTER)
    def intersects(self, other):
        try:
            return self.__hitbox.intersects(other.__hitbox)
        except AttributeError:
            return self.__hitbox.intersects(other)
        except:
            pass
    def move(self, dx, dy):
        self.__canvas.move(self.__rectangle_id, dx, dy)
        self.__canvas.move(self.__number_id, dx, dy)
        self.__hitbox.move(dx, dy)
    def moveto(self, new_x, new_y):
        self.__canvas.moveto(self.__rectangle_id, new_x, new_y)
        self.__canvas.moveto(self.__number_id, new_x, new_y)
        self.__hitbox.moveto(new_x, new_y)
    def take(self):
        if not self.__taken:
            self.__taken = True
            self.__update()
            
    def release(self):
        if self.__taken:
            self.__taken = False
            self.__update()
    def __update(self):
        if self.__taken:
            self.__canvas.itemconfig(self.__number_id, fill='blue')
        elif self.__x == self.__hitbox.x and self.__y == self.__hitbox.y:
            self.__canvas.itemconfig(self.__number_id, fill='green')
        else:
            self.__canvas.itemconfig(self.__number_id, fill='black')
    def get_x(self):
        return self.__x
    def get_y(self):
        return self.__y
    def __str__(self):
        return f'{self.__x}, {self.__y}, {self.__hitbox}'
class Hitbox:
    def __set_x(self, x):
        self.__x = x
    def __set_y(self, y):
        self.__y = y
    def __set_width(self, width):
        if width < 0:
            width = 0
        self.__width = width
    def __set_height(self, height):
        if height < 0:
            height = 0
        self.__height = height

    def __init__(self, x, y, width, height):
        self.__x = x
        self.__y = y
        self.__set_width(width)
        self.__set_height(height)

    def __get_x(self):
        return self.__x
    def __get_y(self):
        return self.__y
    def __get_width(self):
        return self.__width
    def __get_height(self):
        return self.__height
    def moveto(self, x, y):
        self.__set_x(x)
        self.__set_y(y)
    def move(self, dx, dy):
        self.__set_x(dx + self.__get_x())
        self.__set_y(dy + self.__get_y())
    def __get_top(self):
        return self.y
    def __get_botom(self):
        return self.y + self.height
    def __get_left(self):
        return self.x
    def __get_right(self):
        return self.x + self.width

    def intersects(self, other):
        # Другой левее
        if self.left > other.right:
            return False
        # Другой правее
        elif self.right < other.left:
            return False
        # Другой выше
        elif self.top > other.botom:
            return False
        # Другой ниже
        elif self.botom < other.top:
            return False
        else:
            return True

    x = property(__get_x, __set_x)
    y = property(__get_y, __set_y)
    width = property(__get_width, __set_width)
    height = property(__get_height, __set_height)
    left = property(__get_left)
    right = property(__get_right)
    top = property(__get_top)
    botom = property(__get_botom)  
    def __str__(self):
        return f'{self.__x}, {self.__y}, {self.__width}, {self.__height}'