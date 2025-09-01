from hub import light_matrix, light, port, sound
import motor, color, time, color_sensor, distance_sensor, force_sensor

pixels = [100] * 25


def Pixel(h, w, b):
    # only draw if inside LED range
    if 0 <= h <= 4 and 0 <= w <= 4:
        light_matrix.set_pixel(h, w, b)
    
def erase(h, w):
    Pixel(h, w, 0)

def clear():
    light_matrix.clear()

def showImage(image):
    light_matrix.show(image)

def hubbutton(Color):
    if Color == "color.RED":
      light.color(light.POWER, color.RED)
    elif Color == "color.GREEN":
      light.color(light.POWER, color.GREEN)
    elif Color == "color.BLUE":
      light.color(light.POWER, color.BLUE)
    elif Color == "color.ORANGE":
      light.color(light.POWER, color.ORANGE)
    elif Color == "color.WHITE":
      light.color(light.POWER, color.WHITE)
    elif Color == "color.PURPLE":
      light.color(light.POWER, color.PURPLE)
    elif Color == "color.MAGENTA":
      light.color(light.POWER, color.MAGENTA)
    elif Color == "color.YELLOW":
      light.color(light.POWER, color.YELLOW)
    elif Color == "color.AZURE":
      light.color(light.POWER, color.AZURE)
    elif Color == "color.BLACK":
      light.color(light.POWER, color.BLACK)
    else:
        print("The color is not assinged!")
        pass

def Motor(Port, time, vel):

  Time = (time * 1000)
  Vel = (vel * 10)
  if Port == "A":
    motor.run_for_time(port.A, Time, Vel)
  elif Port == "B":
    motor.run_for_time(port.B, Time, Vel)
  elif Port == "C":
    motor.run_for_time(port.C, Time, Vel)
  elif Port == "D":
    motor.run_for_time(port.D, Time, Vel)
  elif Port == "E":
    motor.run_for_time(port.E, Time, Vel)
  elif Port == "F":
    motor.run_for_time(port.F, Time, Vel)

def playBEEP(Frequency,Duration,Volume):
  sound.beep(Frequency, Duration, Volume)

def getColor(Port):
  if Port == "A":
    if color_sensor.color(port.A) is color.RED:
      return "color.RED"
    if color_sensor.color(port.A) is color.BLUE:
      return "color.BLUE"
    if color_sensor.color(port.A) is color.GREEN:
      return "color.GREEN"
    if color_sensor.color(port.A) is color.ORANGE:
      return "color.ORANGE"
    if color_sensor.color(port.A) is color.MAGENTA:
      return "color.MAGENTA"
    if color_sensor.color(port.A) is color.YELLOW:
      return "color.YELLOW"
    if color_sensor.color(port.A) is color.AZURE:
      return "color.AZURE"
    if color_sensor.color(port.A) is color.BLACK:
      return "color.BLACK"
    if color_sensor.color(port.A) is color.WHITE:
      return "color.WHITE"
  
  if Port == "B":
    if color_sensor.color(port.B) is color.RED:
      return "color.RED"
    if color_sensor.color(port.B) is color.BLUE:
      return "color.BLUE"
    if color_sensor.color(port.B) is color.GREEN:
      return "color.GREEN"
    if color_sensor.color(port.B) is color.ORANGE:
      return "color.ORANGE"
    if color_sensor.color(port.B) is color.MAGENTA:
      return "color.MAGENTA"
    if color_sensor.color(port.B) is color.YELLOW:
      return "color.YELLOW"
    if color_sensor.color(port.B) is color.AZURE:
      return "color.AZURE"
    if color_sensor.color(port.B) is color.BLACK:
      return "color.BLACK"
    if color_sensor.color(port.B) is color.WHITE:
      return "color.WHITE"

  if Port == "C":
    if color_sensor.color(port.C) is color.RED:
      return "color.RED"
    if color_sensor.color(port.C) is color.BLUE:
       return "color.BLUE"
    if color_sensor.color(port.C) is color.GREEN:
      return "color.GREEN"
    if color_sensor.color(port.C) is color.ORANGE:
      return "color.ORANGE"
    if color_sensor.color(port.C) is color.MAGENTA:
      return "color.MAGENTA"
    if color_sensor.color(port.C) is color.YELLOW:
      return "color.YELLOW"
    if color_sensor.color(port.C) == color.AZURE:
      return "color.AZURE"
    if color_sensor.color(port.C) == color.BLACK:
      return "color.BLACK"
    if color_sensor.color(port.C) == color.WHITE:
      return "color.WHITE"

  if Port == "D":
    if color_sensor.color(port.D) is color.RED:
      return "color.RED"
    if color_sensor.color(port.D) is color.BLUE:
      return "color.BLUE"
    if color_sensor.color(port.D) is color.GREEN:
      return "color.GREEN"
    if color_sensor.color(port.D) is color.ORANGE:
      return "color.ORANGE"
    if color_sensor.color(port.D) is color.MAGENTA:
      return "color.MAGENTA"
    if color_sensor.color(port.D) is color.YELLOW:
      return "color.YELLOW"
    if color_sensor.color(port.D) is color.AZURE:
      return "color.AZURE"
    if color_sensor.color(port.D) is color.BLACK:
      return "color.BLACK"
    if color_sensor.color(port.D) is color.WHITE:
      return "color.WHITE"

  if Port == "E":
    if color_sensor.color(port.E) is color.RED:
      return "color.RED"
    if color_sensor.color(port.E) is color.BLUE:
      return "color.BLUE"
    if color_sensor.color(port.E) is color.GREEN:
      return "color.GREEN"
    if color_sensor.color(port.E) is color.ORANGE:
      return "color.ORANGE"
    if color_sensor.color(port.E) is color.MAGENTA:
      return "color.MAGENTA"
    if color_sensor.color(port.E) is color.YELLOW:
      return "color.YELLOW"
    if color_sensor.color(port.E) is color.AZURE:
      return "color.AZURE"
    if color_sensor.color(port.E) is color.BLACK:
      return "color.BLACK"
    if color_sensor.color(port.E) is color.WHITE:
      return "color.WHITE"

  if Port == "F":
    if color_sensor.color(port.F) is color.RED:
      return "color.RED"
    if color_sensor.color(port.F) is color.BLUE:
      return "color.BLUE"
    if color_sensor.color(port.F) is color.GREEN:
      return "color.GREEN"
    if color_sensor.color(port.F) is color.ORANGE:
      return "color.ORANGE"
    if color_sensor.color(port.F) is color.MAGENTA:
      return "color.MAGENTA"
    if color_sensor.color(port.F) is color.YELLOW:
      return "color.YELLOW"
    if color_sensor.color(port.F) is color.AZURE:
      return "color.AZURE"
    if color_sensor.color(port.F) is color.BLACK:
      return "color.BLACK"
    if color_sensor.color(port.F) is color.WHITE:
      return "color.WHITE"

def distance(Port):
  if Port == "A":
    return distance_sensor.distance(port.A)
  if Port == "B":
    return distance_sensor.distance(port.B)
  if Port == "C":
    return distance_sensor.distance(port.C)
  if Port == "D":
    return distance_sensor.distance(port.D)
  if Port == "E":
    return distance_sensor.distance(port.E)
  if Port == "F":
    return distance_sensor.distance(port.F)

def distancePixel(Port, Y, X, brightness):
  if Port == "A":
    distance_sensor.set_pixel(port.A, X, Y, brightness)
  if Port == "B":
    distance_sensor.set_pixel(port.B, X, Y, brightness)
  if Port == "C":
    distance_sensor.set_pixel(port.C, X, Y, brightness)
  if Port == "D":
    distance_sensor.set_pixel(port.D, X, Y, brightness)
  if Port == "E":
    distance_sensor.set_pixel(port.E, X, Y, brightness)
  if Port == "F":
    distance_sensor.set_pixel(port.F, X, Y, brightness)

def get_button(Port):
  if Port == "A":
    return force_sensor.force(port.A)
  if Port == "B":
    return force_sensor.force(port.B)
  if Port == "C":
    return force_sensor.force(port.C)
  if Port == "D":
    return force_sensor.force(port.D)
  if Port == "E":
    return force_sensor.force(port.E)
  if Port == "F":
    return force_sensor.force(port.F)
