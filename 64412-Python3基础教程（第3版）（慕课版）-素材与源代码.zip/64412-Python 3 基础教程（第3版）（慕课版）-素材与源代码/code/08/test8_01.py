# test8_01.py：绘制五角星
import turtle as t  # 导入turtle库

print(t.pen())

t.goto(0, 100)  # 移动画笔到坐标(0,100)
t.left(180)  # 另画笔向左旋转180度
t.pu()  # 抬起画笔
t.begin_poly()  # 开始记录多边形
t.circle(100, steps=5)  # 绘制正五边形，画笔已抬起，不会绘制出图形
t.end_poly()  # 结束记录多边形
p = t.get_poly()  # 获得正五边形定点坐标，用于绘制五角星
t.color("red")  # 设置绘图颜色
t.pensize(2)  # 设置画笔粗细
t.pd()  # 放下画笔，开始绘图
t.circle(100)  # 画圆，半径为100
t.begin_fill()  # 开始填充
t.goto(p[2])  # 开始绘制五角星
t.goto(p[4])
t.goto(p[1])
t.goto(p[3])
t.goto(p[0])
t.end_fill()  # 结束填充，封闭区域被填充颜色
t.hideturtle()  # 隐藏画笔
t.done()  # 开始事件循环，等待用户操作
