import sys
data = open(r'target\release\rampa.exe', 'rb').read()
for s in ['简体中文', '一键优化', '正在应用…', '土耳其语补丁', '着色器', '超分辨率', '贴图距离（全部）', '游戏默认', '画面与速度', '高性能显卡', '前进', '左键', 'Kerosene 默认也是 F5']:
    print(s, data.find(s.encode('utf-8')) != -1)