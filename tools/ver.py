"""올리기 전에 한 번 돌린다: python3 tools/ver.py 8
모든 js 불러오기에 같은 번호를 붙여, 방금 올린 파일과 전에 받아 둔 파일이 섞여 안 열리는 일을 막는다."""
import re,sys,glob,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');v=sys.argv[1]
for f in glob.glob(R+'/js/*.js'):
    s=open(f).read();s=re.sub(r"(from ?'\./\w+\.js)(\?v=\d+)?'",rf"\1?v={v}'",s);open(f,'w').write(re.sub(r"(import\('\./\w+\.js)(\?v=\d+)?'",rf"\1?v={v}'",s))
for f in(R+'/index.html',R+'/check.html'):s=open(f).read();open(f,'w').write(re.sub(r"(style\.css|game\.js|net\.js)\?v=\d+",rf"\1?v={v}",s))
