# test8_13.py：实现计时动画
import turtle
import random
import time
# getNextAngle()函数生成一个角度
# 函数根据当前窗口大小，在窗口中随机选择一个点，用选择的点计算一个角度作为画笔新的运动方向
def getNextAngle():
    width = turtle.window_width()  # 获得当前窗口宽度
    height = turtle.window_height()  # 获得当前窗口高度
    x = random.randint(-int(width/2)+50, int(width/2)-50)  # 获得随机x坐标
    y = random.randint(-int(height/2)+50, int(height/2)-50)  # 获得随机y坐标
    return turtle.towards(x, y)  # 返回画笔新的运动方向

# run()函数让画笔在窗口中运动
# 根据窗口重设画布大小，当画笔超出边框时，改变画笔方向继续运动


def run():
    width = turtle.window_width()  # 获得当前窗口宽度
    height = turtle.window_height()  # 获得当前窗口高度
    turtle.screensize(width, height)  # 重新设置画布大小
    turtle.fd(10)  # 沿当前方向前进10个像素
    # 计算是否需要改变运动方向
    x = turtle.xcor()
    y = turtle.ycor()
    if x < -width/2+psize or x > width/2-psize or y < -height/2+psize or y > height/2-psize:
        turtle.setheading(getNextAngle())  # 超出边框时设置新的运动方向
    if running:
        turtle.ontimer(run, 100)  # 0.1秒后调用函数本身，实现海龟连续运动

# start()函数在鼠标单击绘图窗口时调用，使海龟继续运动


def start(x, y):
    global running
    running = True
    run()
# stop()函数在鼠标右键单击绘图窗口时调用，使海龟停止运动


def stop(x, y):
    global running
    running = False

# printTime()函数在绘图窗口左上角实时输出当前日期、时间和程序运行时间


def printTime():
    width = turtle.window_width()  # 获得当前窗口宽度
    height = turtle.window_height()  # 获得当前窗口高度
    turtle2.clear()  # 清除原有输出
    turtle2.up()
    turtle2.goto(-int(width/2)+50, int(height/2)-50)  # 将画笔移动到时间输出位置
    time2 = time.perf_counter()
    t = time2-time1  # 计算程序已运行时间
    h = int(t//3600)  # 获得小时数
    m = int((t-h*3600)//60)  # 获得分钟数
    s = t-h*3600-m*60  # 获得秒数
    ts = time.strftime('%Y-%m-%d %H:%M:%S')
    turtle2.write('当前时间：%s' % ts, font=("宋体", 14, "normal"))
    turtle2.goto(-int(width/2)+50, int(height/2)-80)  # 将画笔移动到时间输出位置
    turtle2.write('程序已运行：%s小时%s分%.2f秒' % (h, m, s), font=("宋体", 14, "normal"))
    turtle.ontimer(printTime, 1000)  # 1秒后调用程序本身，刷新时间


turtle2 = turtle.Turtle()  # 获得第二支画笔，用于输出时间
turtle2.ht()  # 隐藏画笔形状
time1 = time.perf_counter()  # 记录程序开始运行的时间
turtle.shape('turtle')  # 设置画笔形状为海龟
turtle.up()  # 默认的画笔只运动，不绘图，所以抬起画笔
turtle.pencolor('blue')  # 设置画笔颜色
turtle.speed(0)  # 设置最快速度绘图
psize = 10
turtle.pensize(psize)  # 设置画笔粗细
turtle.resizemode('auto')  # 使画笔根据粗细自动调整画笔形状大小
running = True  # 设置海龟运动标志，running为True时运动，否则停止
turtle.onscreenclick(start)  # 绑定屏幕鼠标单击事件处理函数
turtle.onscreenclick(stop, 3, True)  # 绑定屏幕鼠标右键单击事件处理函数
turtle.listen()
printTime()  # 输出时间
run()  # 使默认画笔运动
turtle.done()
