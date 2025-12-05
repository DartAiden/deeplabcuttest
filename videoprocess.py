import pandas as pd
import os
import cv2 as cv
import numpy as np
vidpath = r"C:\Users\adart\OneDrive\Documentos\GitHub\deeplabcuttest\SFi"
config = r"C:\Users\adart\OneDrive\Documentos\GitHub\deeplabcuttest\MouseLickProject-adart-2025-11-26\config.yaml"
viddict = {os.path.join(vidpath, i) : [os.path.join(vidpath, j) for j in os.listdir(vidpath) if i[:3] == j[:3] and j[-3:] == "csv"][0] for i in os.listdir(vidpath) if i[-3:] == "mp4"}
tonguethreshold = 0.7
huethreshold = 500
display = False
lowrange  = np.array([90, 120, 120])
highrange = np.array([130, 255, 255])

font = cv.FONT_HERSHEY_SIMPLEX
org = (00, 185)
stimorg = (00,320)
fontscale = 1
color= (0,0,0)
thickness = 2


for vid, pos in viddict.items():
    currcount = 2
    cap = cv.VideoCapture(vid)
    ret = True
    initialized = False
    licks = []
    stims = []
    stimming = False
    df = pd.read_csv(pos)
    print(f"NOW PROCESSING {vid}")
    
    fourcc = cv.VideoWriter_fourcc(*"XVID")
    fps = int(cap.get(cv.CAP_PROP_FPS))
    width = int(cap.get(cv.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv.CAP_PROP_FRAME_HEIGHT))
    writer = cv.VideoWriter(vid.replace(".mp4", "_ANNOTATED.mp4"), fourcc,fps, (width, height))
    times = []
    while ret:
        ret, disp = cap.read()
        if not ret or disp is None:
            break
        hsv = cv.cvtColor(disp, cv.COLOR_BGR2HSV)

        if not initialized:
            hsvval = (np.sum(cv.inRange(hsv, lowrange, highrange))+25) * huethreshold
            initialized = True
            lick = False
            stimming = False
        else:
            stimming = np.sum(cv.inRange(hsv, lowrange, highrange)) > hsvval
        ts = cap.get(cv.CAP_PROP_POS_MSEC)/1000
        tonguex = (df.iloc[currcount]['DLC_resnet50_MouseLickProjectNov26shuffle1_10000.6'])
        tonguey = (df.iloc[currcount]['DLC_resnet50_MouseLickProjectNov26shuffle1_10000.7'])
        lickprob = (df.iloc[currcount]['DLC_resnet50_MouseLickProjectNov26shuffle1_10000.8'])
        if float(lickprob) > tonguethreshold:
            lick = True
            disp = cv.circle(disp, (int(float(tonguex)), int(float(tonguey))), 5, (0, 0, 255), -1)
        else:
            lick = False
        if lick:
            licks.append(1)
            disp = cv.putText(disp, "LICKING", org, font, #Insert the annotation over the image
            fontscale, color, thickness, cv.LINE_AA)
        else:
            licks.append(0)
            disp = cv.putText(disp, "NOT LICKING", org, font, #Insert the annotation over the image
            fontscale, color, thickness, cv.LINE_AA)  
        if stimming:
            stims.append(1)
            disp = cv.putText(disp, "STIMULATING", stimorg, font, #Insert the annotation over the image
            fontscale, color, thickness, cv.LINE_AA)  
        else:
            stims.append(0)
            disp = cv.putText(disp, "NOT STIMULATING", stimorg, font, #Insert the annotation over the image
            fontscale, color, thickness, cv.LINE_AA)  
        if display:
            cv.imshow('Licking',disp)
            if cv.waitKey(1) == ord('q'):
                break
        times.append(ts)
        writer.write(disp)
        currcount += 1
    writer.release()
    completedf = pd.DataFrame({"Times" : times, "Lick_Signal" : licks, "Stim_Signal" : stims}) #Write out the file
    completetitle = vid.replace('.mp4','_complete.csv')
    completedf.to_csv(completetitle, index=False)