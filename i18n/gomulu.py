import sys
data = open(r'target\debug\rampa.exe', 'rb').read()
for s in ['简体中文', '一键优化', '正在应用…', '土耳其语补丁', '着色器']:
    print(s, data.find(s.encode('utf-8')) != -1)