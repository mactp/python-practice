# Layer 1 — ENGINE  (a function; exact same shape as calc)
def convert(temp, scale):
    if scale == "C":
        return temp * 9/5 + 32      # Celsius in, Fahrenheit out
    elif scale == "F":
        return (temp - 32) * 5/9    # Fahrenheit in, Celsius out
    else:
        return "unknown scale"

# Layer 2 — DRIVER  (collect, convert, call, show)
temp = float(input("temperature: "))
scale = input("scale (C/F): ")       # stays a string — just like op
print(convert(temp, scale))

# Layer 3 — LOOP  (wrap the driver so it repeats)
while True:
    temp = float(input("temperature: "))
    scale = input("scale (C/F): ")
    print(convert(temp, scale))

# Layer 4 — GUARD  (wrap the line that can crash)
#   float(input(...)) throws ValueError on "banana".
#   A try goes round the collect-and-print, an except sits under it,
#   so a bad number drops into except and the loop comes round again.