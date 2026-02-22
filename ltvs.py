import math
import re
def lcm(a,b):
    result = math.lcm(a,b)
    return result
def main():
    print("Enter the equation in the form ax+by=c")
    eq1 = input("Enter the first equation:")
    eq2 = input("Enter the second equation: ")
    number1 = re.findall(r'-?\d*\.?\d+', eq1)
    var1 = [float(x) if '.' in x else int(x) for x in number1]
    number2 = re.findall(r'-?\d*\.?\d+', eq2)
    var2 = [float(x) if '.' in x else int(x) for x in number2]
    lcmx = lcm(var1[0], var2[0])
    mul1 = lcmx//var1[0]
    mul2 = lcmx//var2[0]
    var1 = list(map(lambda x: x *mul1, var1))
    var1 = list(map(lambda x: x *mul2, var1))
    if var1[0] == var2[0]:
        var1 = list(map(lambda x: x *(-1), var1))
        varnet = [var1[i] + var2[i] for i in range(len(var1))]
        if(varnet[1] == 0):
            print("The system has no solution")
            return
        print(f"The solution is y={varnet[2]/varnet[1]}, x={(var2[2]-(varnet[2]/varnet[1])*var2[1])/var2[0]}")
    else:
        varnet = [var1[i] - var2[i] for i in range(len(var1))]
        if(varnet[1] == 0):
            print("The system has no solution")
            return
        print(f"The solution is y={varnet[2]/varnet[1]}, x={(varnet[2]/varnet[1])*varnet[0]/varnet[1]}")
if __name__ == "__main__":    
    main()