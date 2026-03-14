import os
import pygame as pg
import random

currentTime = 138456
currentScore = 5

def drawText(screen, text, textColorTuple, textPositionTuple):
    font = pg.font.Font(None, 50)
    textObj = font.render(text, 1, textColorTuple)
    screen.blit(textObj, textPositionTuple)
    return


class DrawBackground():
    def __init__(self, screen, gridSize, leaveEdgeSpace, backgroundColor, lineColor, lineWidth, textColorTuple):
        self.screen = screen
        self.gridSize = gridSize
        self.leaveEdgeSpace = leaveEdgeSpace
        self.widthLineStepSpace = int(screen.get_width() / (gridSize + 2 * self.leaveEdgeSpace))
        self.heightLineStepSpace = int(screen.get_height() / (gridSize + 2 * self.leaveEdgeSpace))
        self.backgroundColor = backgroundColor
        self.lineColor = lineColor
        self.lineWidth = lineWidth
        self.textColorTuple = textColorTuple

    def __call__(self,currentTime, currentScore):
        currentTime = 138456
        currentScore = 5
        self.screen.fill((0, 0, 0))
        pg.draw.rect(self.screen, self.backgroundColor, pg.Rect(int(self.leaveEdgeSpace * self.widthLineStepSpace), int(self.leaveEdgeSpace * self.heightLineStepSpace),
                                                                int(self.gridSize * self.widthLineStepSpace), int(self.gridSize * self.heightLineStepSpace)))
        for i in range(self.gridSize + 1):
            pg.draw.line(self.screen, self.lineColor, [int((i + self.leaveEdgeSpace) * self.widthLineStepSpace), int(self.leaveEdgeSpace * self.heightLineStepSpace)],
                         [int((i + self.leaveEdgeSpace) * self.widthLineStepSpace), int((self.gridSize + self.leaveEdgeSpace) * self.heightLineStepSpace)], self.lineWidth)
            pg.draw.line(self.screen, self.lineColor, [int(self.leaveEdgeSpace * self.widthLineStepSpace), int((i + self.leaveEdgeSpace) * self.heightLineStepSpace)],
                         [int((self.gridSize + self.leaveEdgeSpace) * self.widthLineStepSpace), int((i + self.leaveEdgeSpace) * self.heightLineStepSpace)], self.lineWidth)
        return


class DrawNewState():
    def __init__(self, screen, drawBackground, targetColor, playerColor, targetRadius, playerRadius):
        self.screen = screen
        self.drawBackground = drawBackground
        self.targetColor = targetColor
        self.playerColor = playerColor
        self.targetRadius = targetRadius
        self.playerRadius = playerRadius
        self.leaveEdgeSpace = drawBackground.leaveEdgeSpace
        self.widthLineStepSpace = drawBackground.widthLineStepSpace
        self.heightLineStepSpace = drawBackground.heightLineStepSpace

    def __call__(self, targetPositionA, targetPositionB, playerPosition):
        self.drawBackground(currentTime, currentScore)
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    pg.quit()
                    exit()

        pg.draw.rect(self.screen, self.targetColor, [int((targetPositionA[0] + self.leaveEdgeSpace + 0.2) * self.widthLineStepSpace),
                                                     int((targetPositionA[1] + self.leaveEdgeSpace + 0.2) * self.heightLineStepSpace), self.targetRadius * 2, self.targetRadius * 2])
        pg.draw.rect(self.screen, self.targetColor, [int((targetPositionB[0] + self.leaveEdgeSpace + 0.2) * self.widthLineStepSpace),
                                                     int((targetPositionB[1] + self.leaveEdgeSpace + 0.2) * self.heightLineStepSpace), self.targetRadius * 2, self.targetRadius * 2])
        pg.draw.circle(self.screen, self.playerColor, [int((playerPosition[0] + self.leaveEdgeSpace + 0.5) * self.widthLineStepSpace),
                                                       int((playerPosition[1] + self.leaveEdgeSpace + 0.5) * self.heightLineStepSpace)], self.playerRadius)
        pg.display.flip()
        return self.screen


class DrawNewStateDyadic():
    def __init__(self, screen, drawBackground, targetColor, playerColor, player2Color, textcolor, targetRadius, playerRadius):
        self.screen = screen
        self.drawBackground = drawBackground
        self.targetColor = targetColor
        self.playerColor = playerColor
        self.player2Color = player2Color
        self.textColor = textcolor
        self.targetRadius = targetRadius
        self.playerRadius = playerRadius
        self.leaveEdgeSpace = drawBackground.leaveEdgeSpace
        self.widthLineStepSpace = drawBackground.widthLineStepSpace
        self.heightLineStepSpace = drawBackground.heightLineStepSpace

    def __call__(self, targetPositionA, targetPositionB, playerPosition, player2Position):
        self.drawBackground(currentTime, currentScore)
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    pg.quit()
                    exit()

        pg.draw.rect(self.screen, self.targetColor, [int((targetPositionA[0] + self.leaveEdgeSpace + 0.2) * self.widthLineStepSpace),
                                                     int((targetPositionA[1] + self.leaveEdgeSpace + 0.2) * self.heightLineStepSpace), self.targetRadius * 2, self.targetRadius * 2])
        pg.draw.rect(self.screen, self.targetColor, [int((targetPositionB[0] + self.leaveEdgeSpace + 0.2) * self.widthLineStepSpace),
                                                     int((targetPositionB[1] + self.leaveEdgeSpace + 0.2) * self.heightLineStepSpace), self.targetRadius * 2, self.targetRadius * 2])

        if (playerPosition[0] == player2Position[0]) and playerPosition[1] == player2Position[1]:
            scalingSize = 2/3
            
            pg.draw.circle(self.screen, self.playerColor,
                           [int((playerPosition[0] + self.leaveEdgeSpace + (1-scalingSize)) * self.widthLineStepSpace),
                            int((playerPosition[1] + self.leaveEdgeSpace + (1-scalingSize)) * self.heightLineStepSpace)],
                            int(scalingSize * self.playerRadius))

            pg.draw.circle(self.screen, self.player2Color,
                           [int((player2Position[0] + self.leaveEdgeSpace + scalingSize) * self.widthLineStepSpace),
                            int((player2Position[1] + self.leaveEdgeSpace + scalingSize) * self.heightLineStepSpace)],
                            int(scalingSize * self.playerRadius))
        else:
            scalingSize = 2/3
            pg.draw.circle(self.screen, self.playerColor,
                           [int((playerPosition[0] + self.leaveEdgeSpace + 0.5) * self.widthLineStepSpace),
                            int((playerPosition[1] + self.leaveEdgeSpace + 0.5) * self.heightLineStepSpace)],
                            int(scalingSize * self.playerRadius))

            pg.draw.circle(self.screen, self.playerColor2,
                           [int((player2Position[0] + self.leaveEdgeSpace + 0.5) * self.widthLineStepSpace),
                            int((player2Position[1] + self.leaveEdgeSpace + 0.5) * self.heightLineStepSpace)],
                           int(scalingSize * self.playerRadius))         

        pg.display.flip()
        return self.screen


class DrawNewStateQuaternary():
    def __init__(self, screen, drawBackground, playerColor, player2Color, textcolor, targetRadius, playerRadius):
        self.screen = screen
        self.drawBackground = drawBackground
        self.playerColor = playerColor
        self.player2Color = player2Color
        self.textColor = textcolor
        self.targetRadius = targetRadius
        self.playerRadius = playerRadius
        self.leaveEdgeSpace = drawBackground.leaveEdgeSpace
        self.widthLineStepSpace = drawBackground.widthLineStepSpace
        self.heightLineStepSpace = drawBackground.heightLineStepSpace

    def __call__(self, targetColor1, targetColor2, targetPositionA1, targetPositionA2, targetPositionB1, targetPositionB2, playerPosition, player2Position):
        self.targetColor1 = targetColor1
        self.targetColor2 = targetColor2
        currentTime = 138456
        currentScore = 5
        self.drawBackground(currentTime,currentScore)
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    pg.quit()
                    exit()

        pg.draw.rect(self.screen, self.targetColor1, [int((targetPositionA1[0] + self.leaveEdgeSpace + 0.2) * self.widthLineStepSpace),
                                                     int((targetPositionA1[1] + self.leaveEdgeSpace + 0.2) * self.heightLineStepSpace), self.targetRadius * 2, self.targetRadius * 2])
        pg.draw.rect(self.screen, self.targetColor1, [int((targetPositionA2[0] + self.leaveEdgeSpace + 0.2) * self.widthLineStepSpace),
                                                     int((targetPositionA2[1] + self.leaveEdgeSpace + 0.2) * self.heightLineStepSpace), self.targetRadius * 2, self.targetRadius * 2])
        pg.draw.rect(self.screen, self.targetColor2, [int((targetPositionB1[0] + self.leaveEdgeSpace + 0.2) * self.widthLineStepSpace),
                                                      int((targetPositionB1[1] + self.leaveEdgeSpace + 0.2) * self.heightLineStepSpace), self.targetRadius * 2, self.targetRadius * 2])
        pg.draw.rect(self.screen, self.targetColor2, [int((targetPositionB2[0] + self.leaveEdgeSpace + 0.2) * self.widthLineStepSpace),
                                                     int((targetPositionB2[1] + self.leaveEdgeSpace + 0.2) * self.heightLineStepSpace), self.targetRadius * 2, self.targetRadius * 2])

        #坐标形式是[x,y,length,width]

        #pg.draw.circle(self.screen, self.playerColor, [int((playerPosition[0] + self.leaveEdgeSpace + 0.5) * self.widthLineStepSpace),int((playerPosition[1] + self.leaveEdgeSpace + 0.5) * self.heightLineStepSpace)], self.playerRadius)
        #pg.draw.circle(self.screen, self.player2Color, [int((player2Position[0] + self.leaveEdgeSpace + 0.5) * self.widthLineStepSpace),int((player2Position[1] + self.leaveEdgeSpace + 0.5) * self.heightLineStepSpace)], self.playerRadius)

        if (playerPosition[0] == player2Position[0]) and playerPosition[1] == player2Position[1]:
            scalingSize = 2/3
            
            pg.draw.circle(self.screen, self.playerColor,
                           [int((playerPosition[0] + self.leaveEdgeSpace + (1-scalingSize)) * self.widthLineStepSpace),
                            int((playerPosition[1] + self.leaveEdgeSpace + (1-scalingSize)) * self.heightLineStepSpace)],
                            int(scalingSize * self.playerRadius))

            pg.draw.circle(self.screen, self.player2Color,
                           [int((player2Position[0] + self.leaveEdgeSpace + scalingSize) * self.widthLineStepSpace),
                            int((player2Position[1] + self.leaveEdgeSpace + scalingSize) * self.heightLineStepSpace)],
                            int(scalingSize * self.playerRadius))
        else:
            scalingSize = 4/5
            pg.draw.circle(self.screen, self.playerColor,
                           [int((playerPosition[0] + self.leaveEdgeSpace + 0.5) * self.widthLineStepSpace),
                            int((playerPosition[1] + self.leaveEdgeSpace + 0.5) * self.heightLineStepSpace)],
                            int(scalingSize * self.playerRadius))

            pg.draw.circle(self.screen, self.player2Color,
                           [int((player2Position[0] + self.leaveEdgeSpace + 0.5) * self.widthLineStepSpace),
                            int((player2Position[1] + self.leaveEdgeSpace + 0.5) * self.heightLineStepSpace)],
                           int(scalingSize * self.playerRadius))
            
        pg.display.flip()
        return self.screen


class DrawImage():
    def __init__(self, screen):
        self.screen = screen
        self.screenCenter = (self.screen.get_width() / 2, self.screen.get_height() / 2)

    def __call__(self, image):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    pg.quit()
                    exit()
        imageRect = image.get_rect()
        imageRect.center = self.screenCenter
        pause = True
        pg.event.set_allowed([pg.KEYDOWN, pg.KEYUP, pg.QUIT, pg.K_ESCAPE])
        self.screen.fill((0, 0, 0))
        self.screen.blit(image, imageRect)
        pg.display.flip()
        while pause:
            pg.time.wait(10)
            for event in pg.event.get():
                if event.type == pg.KEYDOWN and event.key == pg.K_SPACE:
                    pause = False
                elif event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:
                    pg.quit()
                    exit()
                if event.type == pg.QUIT:
                    pg.quit()
            pg.time.wait(10)
        pg.event.set_blocked([pg.KEYDOWN, pg.KEYUP, pg.QUIT])


class DrawImageDoubleKey(): #这部分表示的应该是双方分别按w和箭头进入游戏
    def __init__(self, screen):
        self.screen = screen
        self.screenCenter = (self.screen.get_width() / 2, self.screen.get_height() / 2)

    def __call__(self, image):
        eventRecord = list()
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    pg.quit()
                    exit()
        imageRect = image.get_rect()
        imageRect.center = self.screenCenter
        pause = True
        pg.event.set_allowed([pg.KEYDOWN, pg.KEYUP, pg.QUIT, pg.K_ESCAPE])
        self.screen.fill((0, 0, 0))
        self.screen.blit(image, imageRect)
        pg.display.flip()
        listen_f = False
        listen_j = False
        while pause:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    pg.quit()
                elif event.type == pg.KEYDOWN and event.key == pg.K_UP:
                    listen_j = True
                    print('up')
                elif event.type == pg.KEYDOWN and event.key == pg.K_w:
                    print('w')
                    listen_f = True
                elif event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:
                    pg.quit()
                    exit()        
            if listen_f and listen_j:
                pause = False
        
        pg.event.set_blocked([pg.KEYDOWN, pg.KEYUP, pg.QUIT, pg.K_ESCAPE])


if __name__ == "__main__":
    pg.init()
    screenWidth = 720
    screenHeight = 720
    screen = pg.display.set_mode((screenWidth, screenHeight))
    gridSize = 15  
    leaveEdgeSpace = 2
    lineWidth = 2
   #backgroundColor = [235, 235, 235]
   #backgroundColor = [215, 215, 215]
    backgroundColor = [190, 230, 190]
    lineColor = [0, 0, 0]
    colors =  [(255, 0, 0), (190, 120, 50), (0, 0, 255), (200, 0, 235), (20,230,60)]
    targetColor1 = random.choice(colors)
    targetColor2 = random.choice([color for color in colors if color != targetColor1])
    #playerColor = [0, 0, 255]
    #player2Color = [40,165,50]
    playerColor = [0, 0, 0]
    player2Color = [255,255,255]
    targetRadius = 10
    playerRadius = 10
    targetPositionA1 = [4, 4] 
    targetPositionB1 = [4, 10]
    targetPositionA2 = [10, 10]
    targetPositionB2 = [10, 4]
    playerPosition = [2, 7]
    player2Position = [12, 7]
    #picturePath = os.path.abspath(os.path.join(os.getcwd(), os.pardir)) + '/Pictures/'
    #restImage = pg.image.load(picturePath + 'rest.png')
    currentTime = 138456
    currentScore = 5
    textColorTuple = (255, 50, 50)
    textcolor=[255,165,255]
    drawBackground = DrawBackground(screen, gridSize, leaveEdgeSpace, backgroundColor, lineColor, lineWidth, textColorTuple)
    drawBackground(currentTime,currentScore)
    drawNewState = DrawNewStateQuaternary(screen, drawBackground, targetColor1, targetColor2, playerColor, playerColor2,textcolor, targetRadius, playerRadius)
    drawNewState(targetPositionA1,targetPositionB1,targetPositionA2,targetPositionB2,playerPosition,player2Position)
    drawImage = DrawImageDoubleKey(screen)
    pg.time.wait(5000)
    pg.quit()
