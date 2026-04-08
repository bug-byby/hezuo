# -*- coding: utf-8 -*-
import cv2
import numpy as np
from yolo.detect     import Yolo_detect_wuzi
from yolo.utils.plots import plot_one_box
import time
import os
import cv2
import io
import requests
from flask import request
from log.MyTextLog import serverLogger
import json
from flask import Flask
import time
import base64
import argparse



# 配置GPU
os.environ["CUDA_VISIBLE_DEVICES"] = '1'
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
basedir = os.path.abspath(os.path.dirname(__file__))

#def parse_opt():
parser = argparse.ArgumentParser()
parser.add_argument('--weights', nargs='+', type=str, default=r'yolo/weight/last.pt',help='model path(s)')
parser.add_argument('--imgsz', '--img', '--img-size', nargs='+', type=int, default=640, help='inference size h,w')
parser.add_argument('--conf', type=float, default=0.25, help='confidence threshold')
parser.add_argument('--iou', type=float, default=0.45, help='NMS IoU threshold')
parser.add_argument('--max', type=int, default=1000, help='maximum detections per image')
parser.add_argument('--augment', default=True, action='store_true', help='augmented inference')
opt = parser.parse_args()

detect =Yolo_detect_wuzi(opt.weights,imgsz=opt.imgsz)
log = serverLogger
app = Flask(__name__)

def cv_imread(image_path):
    cv_img = cv2.imdecode(np.fromfile(image_path, dtype=np.uint8), -1)
    return cv_img

@app.route('/Detect_wuzi', methods=['POST'])
def Detect_wuzi():
    log.logger.warning("代码执行")
    # log.logger.warning(request.form.get('wuzi'));
    

    try:
        img_str = request.form.get('wuzi')
        # img_str = request.form['wuzi']

        # log.logger.warning("****");
        # log.logger.warning(img_str);
        if img_str is None:
            log.logger.error(">>>>>>>>>>>>>>>>>>img base64为空")
            return json.dumps({'status': "002", "message": "base64为空"})

        f= open(r'%s' % img_str, 'rb');
        encode = base64.b64encode(f.read());
        # log.logger.warning("****");
        # log.logger.warning(encode);
        img_byte = base64.b64decode(encode);
        image = np.frombuffer(img_byte, np.uint8)
        image = cv2.imdecode(image, cv2.IMREAD_COLOR)
        # conf_thres = opt.conf,  # confidence threshold
        # iou_thres = opt.iou,  # NMS IOU threshold
        # max_det = opt.max,  # maximum detections per image
        # augment = opt.augment
        result=detect.run(image,conf_thres=opt.conf,iou_thres=opt.iou,max_det=opt.max,augment=opt.augment)
        wuzi_cout=len(result[0])
        if wuzi_cout==0:
            return json.dumps({'status': "000", "message": "no wuzi"})
        else:

            show_re=False
            if show_re:
                for idx, res in enumerate(result[0]):
                    plot_one_box(res[:4], image, label="wuzi", color=(0, 0, 255), line_thickness=3)
                cv2.namedWindow('image',0)
                cv2.imshow('image', image)
                cv2.waitKey(11111)
                cv2.destroyAllWindows()
            return json.dumps({'status': "001", "message":result[0]})

    except Exception as e:
        log.logger.error(">>>>>>>>>>>>>>>>>>底库照片下载错误 {}  ".format(str(e)))
        return json.dumps({'status': "003", "message": "系统出错"})



if __name__ == '__main__':

    app.run(host='0.0.0.0', port=8888)


