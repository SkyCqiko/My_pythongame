def Chack_Where(x, y):
    if x > 800:
        x = 0
    elif x < 0:
        x = 800
    if y < 0:
        y = 600
    elif y > 600:
        y = 0
    return x, y


"""
名称：Chack_Where
作用：边缘检查
"""


def Duihuakuang(x, y, width, highth):
    pg.draw.rect(window, (255, 255, 255), (x, y, width, highth), 0, 10)
    pg.draw.polygon(window, (255, 255, 255), [(x, y + 15), (x - 5, y + highth + 5), (x + width // 5, y + highth)], 0)


"""
名称：Duihuakuang
作用：绘制对话框
"""
import pygame as pg
import random as rd

#初始化
pg.init()
x0 = 340
y0 = 240
x1 = 500
y1 = 300
font = pg.font.Font("MiSans-Regular.otf", 20)

#创建窗口
window = pg.display.set_mode((800, 600))
pg.display.set_caption("码头历险记")

#创建时钟
clock = pg.time.Clock()

#加载文字
txt = "吃到薯条       个"
txt_img = font.render(txt, True, "black")
num = 0
num_img = font.render(str(num), True, "black")
#加载图片

haiou_img = pg.image.load("haiou.bmp")
shutiao_img = pg.image.load("shutiao.bmp")
shutiao_img.set_colorkey("white")
#////////////事件判断///////////////#
isRunning = True
isHere = False
while isRunning:
    for ev in pg.event.get():
        if ev.type == pg.QUIT:
            isRunning = False
            break
        elif ev.type == pg.MOUSEBUTTONDOWN:
            if ev.button == pg.BUTTON_LEFT:
                isHere = True
                break
        x0, y0 = pg.mouse.get_pos()
        x0 = x0 - 32
        y0 = y0 - 32

    #///////////事件判断///////////////#

    #窗口颜色
    window.fill((0, 112, 247))
    #/////////// 游戏图片代码////////////////#
    # Duihuakuang(410,220,100,60)
    window.blit(haiou_img, (x0, y0))
    window.blit(shutiao_img, (x1, y1))
    window.blit(txt_img, (0, 0))
    window.blit(num_img, (80, 0))
    # x0,y0=Chack_Where(x0,y0)
    if x0 in range(x1 - 32, x1 + 32) and y0 in range(y1 - 32, y1 + 32):
        if isHere == True:
            x1 = rd.randint(60, 740)
            y1 = rd.randint(60, 540)
            num += 1
            num_img = font.render(str(num), True, "black")
            isHere = False

    #////////////游戏图片代码///////////////#
    #更新窗口
    pg.display.update()
    clock.tick(60)
#清理画面，退出
pg.quit()
