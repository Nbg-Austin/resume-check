import sys,re
t=open(sys.argv[1],encoding='utf-8').read()
for k in ['教育','经历','技能','项目','联系']:
    print(k,'OK' if k in t else '缺失')
print('字数',len(t))
