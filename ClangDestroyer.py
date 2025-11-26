# Clang does not like it when you try to pass it 20000 args and so basically its a little cringe
def main():
    args = 20000
    start = "var"
    count = 0
    file = open("./HopefullyTHisdoesntreplacesomehtingelse.c", "w+")
    file.write("int iloveargs(")
    for i in range(args):
        count += 1
        file.write(" int var" + str(count))
        if (i < args -1):
            file.write(",")
    file.write("\n){int x =")
    count = 0
    for i in range(args):
        count += 1
        file.write(" var" + str(count))
        if (i < args -1):
            file.write("+")
    file.write(";\n return x;\n}\nint main(){\nint y = iloveargs(\n")
    count = 0
    for i in range(args):
        count += 1
        file.write(str(count))
        if (i < args -1):
            file.write(",")
    file.write(");\nreturn y;\n}")

if __name__ == "__main__":
    main()