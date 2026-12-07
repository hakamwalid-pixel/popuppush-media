exec(open('vw2.py').read())
# post: merged hero big (the wall as one unit) + small "before" strip
W,Hh=1080,1350
b=f'<rect width="{W}" height="{Hh}" fill="{BG}"/>'+DEFS
b+=lock(330,40,0.45)
b+=t(540,225,'٣ شاشات… جدار فيديو واحد',72)
b+=t(540,300,'جدارية وحدة على الشاشات الثلاث',44,HN,600)
setup(286,508,6)
b+=frame_wall(370,'m')+merged(370,'m')
b+=chip(540,985,'✓','وبلمسة ترجع كل شاشة لقسمها: المنيو، العرض، المباراة',760)
b+=t(540,1075,'سهل ومرن: من منصة PopupPush أو من تطبيق PopupPush',32,TX,500)
b+=f'<rect x="320" y="1125" width="440" height="96" rx="48" fill="{HN}"/>'+t(540,1187,'احجز ديمو مجاني',40,BG)
b+=t(540,1290,'ضمن باقة المحتوى · للمطاعم والكافيهات في المملكة',24,T2,400)
open('vw2_post.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" width="{W}" height="{Hh}">{b}</svg>')
