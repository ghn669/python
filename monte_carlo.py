import random
import math
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['WenQuanYi Micro Hei', 'SimHei', 'Arial Unicode MS', 'DejaVu Sans']
pi_true = math.pi
def monte_carlo_pi(n):
    count = 0
    x_in = []
    y_in = []
    x_out = []
    y_out = []
    for i in range(n):
        x = random.random()
        y = random.random()
        if x**2 + y**2 < 1:
            x_in.append(x)
            y_in.append(y)
            count += 1
        else:
            x_out.append(x)
            y_out.append(y)
    pi_estimate =  4*count / n
    absolute_error = abs(pi_estimate - pi_true)
    relative_error = absolute_error / pi_true * 100
    return pi_estimate, absolute_error, relative_error,x_in,y_in,x_out,y_out
def draw_pi(x_in, y_in, x_out, y_out,n,pi_estimate):
    plt.scatter(x_in, y_in, color="red", s=20, marker="o")
    plt.scatter(x_out, y_out, color="blue", s=20, marker="o")
    plt.title(f"投点数量:{n},pi估算值:{pi_estimate:6.4f}")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.xlabel("横坐标 X ")
    plt.ylabel("纵坐标 Y ")
    plt.grid(True)
    plt.savefig(f"投点数量{n}.png", dpi=300, bbox_inches="tight")
    plt.show()
if __name__ == '__main__':
    num = [100,1000,10000,100000]
    print("投点数量   估算值   绝对误差  相对误差")
    for n in num:
        pi_estimate,absolute_error,relative_error,x_in,y_in,x_out,y_out = monte_carlo_pi(n)
        print(f"{n:<6d} : {pi_estimate:6.4f}, {absolute_error:6.4f}, {relative_error:6.4f}%")
        draw_pi(x_in, y_in, x_out, y_out,n,pi_estimate)