import streamlit as st
import streamlit.components.v1 as components
import plotly.graph_objects as go
import pandas as pd
import random
from pathlib import Path

st.set_page_config(
    page_title="آسیا؛ قاره شگفتی‌ها",
    page_icon="🌏",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------- Theme and styles --------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;500;600;700;800&display=swap');
html, body, [class*="css"], [data-testid="stAppViewContainer"] {
    font-family: 'Vazirmatn', sans-serif;
}
.stApp {
    background:
      radial-gradient(circle at 8% 8%, rgba(32,178,170,.13), transparent 25%),
      radial-gradient(circle at 92% 18%, rgba(91,192,190,.12), transparent 26%),
      linear-gradient(145deg, #f3fbfa 0%, #f5f8ff 55%, #eff8f5 100%);
    color: #173b46;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #103f4b 0%, #0c5961 55%, #147d78 100%);
}
[data-testid="stSidebar"] * { color: #f3ffff !important; }
[data-testid="stSidebar"] [data-testid="stRadio"] label { padding: 7px 10px; border-radius: 12px; }
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover { background: rgba(255,255,255,.13); }
h1,h2,h3 { color: #104c57; }
/* Entrance animation: every navigation change gives the new section a soft 3D turn */
@keyframes pageFlipIn {
  0% { opacity:0; transform: perspective(1100px) rotateY(-9deg) translateY(18px) scale(.985); filter:blur(3px); }
  65% { opacity:1; transform: perspective(1100px) rotateY(2deg) translateY(-2px) scale(1.005); filter:blur(0); }
  100% { opacity:1; transform: perspective(1100px) rotateY(0) translateY(0) scale(1); filter:blur(0); }
}
@keyframes sparkleText {
  0%,100% { text-shadow:0 0 2px #fff,0 0 7px #48d8c3,0 0 13px #18a9a0; }
  50% { text-shadow:0 0 4px #fff,0 0 12px #fff09a,0 0 23px #ffc857,0 0 34px #25c6b5; }
}
@keyframes wordHop {
  0%,100% { transform:translateY(0) rotate(-2deg); }
  35% { transform:translateY(-13px) rotate(2deg); }
  65% { transform:translateY(-4px) rotate(-1deg); }
}
@keyframes stickerPop {
  0%,100% { transform:translateY(0) rotate(-8deg) scale(1); }
  50% { transform:translateY(-17px) rotate(9deg) scale(1.12); }
}
@keyframes buttonFlash {
  0% { box-shadow:0 0 0 0 rgba(255,214,102,.0); }
  50% { box-shadow:0 0 0 7px rgba(255,214,102,.22),0 0 24px rgba(31,190,170,.45); }
  100% { box-shadow:0 0 0 0 rgba(255,214,102,0); }
}
[data-testid="stMainBlockContainer"] {
  animation:pageFlipIn .72s cubic-bezier(.2,.8,.2,1) both;
  transform-origin:50% 15%;
}
.hero {
  padding: 30px 24px; border-radius: 25px; color: white; text-align: center;
  background: linear-gradient(115deg,#0d4656,#087e83 55%,#37a889);
  box-shadow: 0 14px 35px rgba(13,70,86,.18); margin-bottom: 20px;
}
.hero h1 { color: white !important; font-size: 2.2rem; margin-bottom: 8px; }
.hero p { color: #e8ffff; font-size: 1.05rem; }
.hero-title-glow { animation:sparkleText 2.2s ease-in-out infinite; }
.spark-words { display:flex; flex-wrap:wrap; justify-content:center; gap:9px; margin:15px auto 0; max-width:900px; }
.spark-word {
  display:inline-block; padding:7px 15px; border-radius:999px; color:#fff9d8;
  border:1px solid rgba(255,255,255,.55); background:linear-gradient(110deg,rgba(255,255,255,.18),rgba(255,220,120,.2),rgba(255,255,255,.12));
  box-shadow:0 0 12px rgba(255,236,150,.22); font-weight:800; animation:wordHop 2.8s ease-in-out infinite;
}
.spark-word:nth-child(2n) { animation-delay:.35s; color:#d5fff9; }
.spark-word:nth-child(3n) { animation-delay:.7s; }
.sticker-cloud { display:flex; flex-wrap:wrap; justify-content:center; align-items:center; gap:10px; padding:8px 0 15px; }
.sticker-cloud span { display:inline-block; font-size:27px; filter:drop-shadow(0 5px 5px rgba(0,0,0,.13)); animation:stickerPop 2.5s ease-in-out infinite; }
.sticker-cloud span:nth-child(2n) { animation-delay:.4s; }
.sticker-cloud span:nth-child(3n) { animation-delay:.8s; }
.info-card {
  background: rgba(255,255,255,.88); border: 1px solid #d6ece9;
  border-radius: 18px; padding: 18px; min-height: 150px;
  box-shadow: 0 8px 24px rgba(23,75,82,.07); margin-bottom: 12px;
}
.info-card h3 { margin-top: 0; color:#087e83; animation:sparkleText 3.2s ease-in-out infinite; }
.info-card { transition:transform .28s ease, box-shadow .28s ease; }
.info-card:hover { transform:translateY(-6px) rotate(-.35deg); box-shadow:0 14px 30px rgba(18,135,130,.18); }
.small-note { color:#52727a; font-size:.9rem; }
.stButton>button {
  border-radius: 12px; border: 0; color: white;
  background: linear-gradient(90deg,#087e83,#20a486);
  font-weight: 700; padding: .55rem 1rem;
}
.stButton>button:hover { background: linear-gradient(90deg,#075e68,#16896f); color:white; transform:translateY(-2px); box-shadow:0 8px 20px rgba(8,126,131,.28); }
.stButton>button:active { animation:buttonFlash .55s ease-out; transform:scale(.97); }
[data-testid="stRadio"] label:hover { filter:brightness(1.12); }
div[data-testid="stMetric"] {
  background: white; padding: 15px; border-radius: 16px;
  border: 1px solid #d9eeeb; box-shadow: 0 5px 16px rgba(0,0,0,.04);
}
hr { border-color: #d3e9e6; }
img { border-radius: 16px; }
@keyframes floatSticker {
  0%,100% { transform: translateY(0) rotate(-5deg); }
  50% { transform: translateY(-11px) rotate(5deg); }
}
.float-sticker {
  display:inline-block; font-size:30px; margin:4px 12px;
  animation:floatSticker 3s ease-in-out infinite;
}
.float-sticker:nth-child(2) { animation-delay:.5s; }
.float-sticker:nth-child(3) { animation-delay:1s; }
</style>
""", unsafe_allow_html=True)

# -------------------- Helpers --------------------
def hero(title, subtitle):
    # Animated vocabulary chips change with the selected lesson section.
    keyword_sets = {
        "کره زمین": ["آسیا", "اقیانوس‌ها", "چرخش زمین", "نقشه"],
        "موقعیت": ["نیمکره شمالی", "اقیانوس آرام", "وسعت", "مرز طبیعی"],
        "ناهمواری": ["هیمالیا", "اورست", "فلات", "جلگه"],
        "رودها": ["یانگ‌تسه", "گنگ", "سد سه‌دره", "آب شیرین"],
        "جلگه": ["آبرفت", "دلتا", "رسوب", "کشاورزی"],
        "آتشفشانی": ["ژاپن", "فیلیپین", "اندونزی", "آتشفشان"],
        "آب‌وهوا": ["سیبری", "باد موسمی", "بارش", "آسیای خشک"],
        "پوشش گیاهی": ["جنگل", "تایگا", "بیابان", "گیاهان گرمسیری"],
        "گالری": ["کوهستان", "رودخانه", "جزیره", "بیابان"],
        "آزمون": ["فکر کن", "یاد بگیر", "امتحان کن", "موفق باشی"],
        "فعالیت": ["نقشه آسیا", "تمرین کن", "پاسخ‌ها", "یادگیری"],
        "واژه‌نامه": ["فلات", "جلگه", "دلتا", "موسمی"]
    }
    keywords = next((v for k, v in keyword_sets.items() if k in title), ["کشف کن", "یاد بگیر", "جغرافیا", "آسیا"])
    chips = "".join(f'<span class="spark-word">{word} ✦</span>' for word in keywords)
    stickers = "".join(f'<span>{emoji}</span>' for emoji in ["🌏", "🦋", "☁️", "✨", "🌈", "🧭", "⭐", "🍃", "💫", "🌸"])
    st.markdown(
        f'<div class="hero"><div><span class="float-sticker">🌏</span><span class="float-sticker">🦋</span><span class="float-sticker">☁️</span><span class="float-sticker">✨</span><span class="float-sticker">🌈</span></div><h1 class="hero-title-glow">{title}</h1><p>{subtitle}</p><div class="spark-words">{chips}</div></div><div class="sticker-cloud">{stickers}</div>',
        unsafe_allow_html=True
    )

def card(title, body, emoji="🌏"):
    st.markdown(f'<div class="info-card"><h3>{emoji} {title}</h3><div>{body}</div></div>', unsafe_allow_html=True)

def image_block(url, caption, width=None):
    try:
        st.image(url, caption=caption, use_container_width=True)
    except Exception:
        st.info("تصویر در دسترس نیست؛ برای نمایش آن اتصال اینترنت را بررسی کن.")

def section_title(title, subtitle=None):
    st.markdown(f"## {title}")
    if subtitle:
        st.caption(subtitle)

# -------------------- Sidebar --------------------
with st.sidebar:
    st.markdown("<div style='text-align:center;padding:8px 0 18px'><div style='font-size:48px'>🌏</div><h2 style='color:white;margin:0'>آسیا؛ قاره شگفتی‌ها</h2><small>سفر تعاملی در جغرافیای آسیا</small></div>", unsafe_allow_html=True)
    page = st.radio(
        "بخش‌های سایت",
        [
            "🏠 صفحه اصلی",
            "🌍 کره زمین سه‌بعدی",
            "📍 موقعیت و وسعت آسیا",
            "🏔️ ناهمواری‌های آسیا",
            "🌊 رودها و دریاچه‌ها",
            "🌾 جلگه‌ها و دلتـاها",
            "🌋 جزایر آتشفشانی",
            "🌦️ آب‌وهوا و بارش",
            "🌳 پوشش گیاهی",
            "🖼️ گالری تصاویر",
            "🧠 آزمون هوشمند",
            "📝 فعالیت‌های درس",
            "📚 واژه‌نامه و نکته‌ها"
        ],
        label_visibility="collapsed"
    )
    st.markdown("---")
    st.markdown("**🎧 موسیقی پس‌زمینه**")
    music_on = st.toggle("فعال‌سازی موسیقی", value=False)
    st.caption("برای پخش موسیقی، فایل دلخواهت را با نام background.mp3 داخل پوشه assets بگذار.")
    if music_on:
        audio_path = Path("assets/background.mp3")
        if audio_path.exists():
            st.audio(str(audio_path), format="audio/mp3")
        else:
            st.warning("فایل assets/background.mp3 هنوز اضافه نشده است.")

# -------------------- Home --------------------
if page == "🏠 صفحه اصلی":
    hero("🌏 آسیا؛ قاره شگفتی‌ها", "از قله‌های بلند هیمالیا تا جلگه‌های حاصلخیز و جزایر آتشفشانی")
    st.markdown("### به سفر آموزشی خودت خوش آمدی!")
    st.write("در این سایت می‌توانی با موقعیت، ناهمواری‌ها، رودها، جلگه‌ها، آب‌وهوا و پوشش گیاهی بزرگ‌ترین قاره جهان آشنا شوی. از منوی کناری بخش دلخواهت را انتخاب کن.")
    cols = st.columns(4)
    metrics = [("۴۴٫۵","میلیون کیلومتر مربع","وسعت تقریبی آسیا"),("بزرگ‌ترین","قاره جهان","از نظر وسعت خشکی"),("هیمالیا","بلندترین رشته‌کوه","در جنوب آسیا"),("یانگ‌تسه","از رودهای بلند آسیا","در شرق آسیا")]
    for c,(v,l,d) in zip(cols,metrics):
        with c:
            st.metric(d, v, l)
    st.markdown("---")
    section_title("🧭 در این سفر چه می‌بینی؟")
    cols = st.columns(3)
    with cols[0]:
        card("طبیعت شگفت‌انگیز", "کوهستان‌ها، فلات‌ها، جلگه‌ها و بیابان‌های گوناگون.", "🏔️")
    with cols[1]:
        card("آب‌وهوا و بارش", "از سرمای سیبری تا باران‌های موسمی جنوب و شرق آسیا.", "🌦️")
    with cols[2]:
        card("یادگیری با بازی", "دانسته‌هایت را با آزمون تعاملی بررسی کن.", "🧠")
    image_block("https://commons.wikimedia.org/wiki/Special:FilePath/Himalayas.jpg", "چشم‌اندازی از رشته‌کوه هیمالیا")
    st.info("راهنما: برای تجربه بهتر، سایت را در حالت عریض باز کن و از منوی کناری بین صفحه‌ها جابه‌جا شو.")

# -------------------- 3D Globe --------------------
elif page == "🌍 کره زمین سه‌بعدی":
    hero("🌍 کره زمین سه‌بعدی", "کره را با ماوس یا انگشت بچرخان و آسیا را پیدا کن")
    st.write("برای چرخاندن کره، روی آن بکش؛ برای بزرگ‌نمایی از چرخ ماوس یا حرکت دو انگشت استفاده کن.")
    globe_html = r"""
    <div id="globe-wrap" style="width:100%;height:590px;border-radius:22px;overflow:hidden;background:radial-gradient(circle,#143c55,#061523);position:relative">
      <div id="loading" style="position:absolute;z-index:2;top:15px;right:15px;color:#d9ffff;font-family:sans-serif">در حال بارگذاری کره زمین...</div>
      <div style="position:absolute;bottom:12px;left:15px;color:#d9ffff;font:13px sans-serif;z-index:2">Drag: rotate · Scroll: zoom</div>
    </div>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js"></script>
    <script>
    (function(){
      const root=document.getElementById('globe-wrap');
      if(!window.THREE){document.getElementById('loading').innerText='برای نمایش کره سه‌بعدی اتصال اینترنت را بررسی کن.';return;}
      const scene=new THREE.Scene();
      const camera=new THREE.PerspectiveCamera(42,root.clientWidth/root.clientHeight,.1,1000);
      camera.position.set(0,0,3.3);
      const renderer=new THREE.WebGLRenderer({antialias:true,alpha:true});
      renderer.setPixelRatio(Math.min(window.devicePixelRatio,2));
      renderer.setSize(root.clientWidth,root.clientHeight);
      root.appendChild(renderer.domElement);
      const controls=new THREE.OrbitControls(camera,renderer.domElement);
      controls.enableDamping=true; controls.minDistance=1.65; controls.maxDistance=6;
      const light=new THREE.DirectionalLight(0xffffff,1.5); light.position.set(5,3,5);scene.add(light);
      scene.add(new THREE.AmbientLight(0x8dbbd0,.75));
      const loader=new THREE.TextureLoader(); loader.crossOrigin='anonymous';
      const geometry=new THREE.SphereGeometry(1,72,72);
      const material=new THREE.MeshPhongMaterial({color:0xffffff,specular:0x334455,shininess:12});
      const earth=new THREE.Mesh(geometry,material);scene.add(earth);
      loader.load('https://threejs.org/examples/textures/planets/earth_atmos_2048.jpg',t=>{material.map=t;material.needsUpdate=true;document.getElementById('loading').style.display='none';},undefined,()=>{document.getElementById('loading').innerText='بافت کره بارگذاری نشد؛ اتصال اینترنت را بررسی کن.';});
      const cloudsMat=new THREE.MeshPhongMaterial({color:0xffffff,transparent:true,opacity:.13});
      const clouds=new THREE.Mesh(new THREE.SphereGeometry(1.008,64,64),cloudsMat);scene.add(clouds);
      const atmosphere=new THREE.Mesh(new THREE.SphereGeometry(1.035,64,64),new THREE.MeshBasicMaterial({color:0x4ab8d2,transparent:true,opacity:.08,side:THREE.BackSide}));scene.add(atmosphere);
      function animate(){requestAnimationFrame(animate);earth.rotation.y+=.00045;clouds.rotation.y+=.0006;controls.update();renderer.render(scene,camera);}
      animate();
      window.addEventListener('resize',()=>{camera.aspect=root.clientWidth/root.clientHeight;camera.updateProjectionMatrix();renderer.setSize(root.clientWidth,root.clientHeight);});
    })();
    </script>
    """
    components.html(globe_html, height=610, scrolling=False)
    st.caption("نکته: بافت کره و کتابخانه سه‌بعدی از اینترنت بارگذاری می‌شوند. کره برای آموزش و مشاهده است، نه نقشه مرزبندی دقیق کشورها.")

# -------------------- Asia location --------------------
elif page == "📍 موقعیت و وسعت آسیا":
    hero("📍 موقعیت و وسعت آسیا", "آسیا از قطب شمال تا نزدیکی استوا امتداد یافته است")
    c1,c2=st.columns([1.2,1])
    with c1:
        card("وسعت و جایگاه", "آسیا بزرگ‌ترین قاره جهان است و بخش عمده آن در نیمکره شمالی و شرقی قرار دارد.", "🧭")
        card("مرزهای طبیعی", "اقیانوس منجمد شمالی در شمال، اقیانوس آرام در شرق و اقیانوس هند در جنوب آسیا قرار دارند.", "🌊")
    with c2:
        image_block("https://commons.wikimedia.org/wiki/Special:FilePath/Asia_satellite_orthographic.jpg", "نمای ماهواره‌ای قاره آسیا")
    fig=go.Figure(go.Scattergeo(lon=[90,120,75,135,45,105],lat=[30,35,45,38,25,5],text=["هیمالیا","شرق چین","آسیای مرکزی","ژاپن","غرب آسیا","جنوب شرق آسیا"],mode="markers+text",textposition="top center",marker=dict(size=10,color="#13a88c")))
    fig.update_geos(projection_type="natural earth",showland=True,landcolor="#e7eee7",showocean=True,oceancolor="#d9eff5", showcountries=True)
    fig.update_layout(height=440,margin=dict(l=0,r=0,t=10,b=0))
    st.plotly_chart(fig,use_container_width=True)

# -------------------- Relief --------------------
elif page == "🏔️ ناهمواری‌های آسیا":
    hero("🏔️ ناهمواری‌های آسیا", "کوهستان‌ها، فلات‌ها و جلگه‌های پهناور")
    c1,c2=st.columns(2)
    with c1:
        image_block("https://commons.wikimedia.org/wiki/Special:FilePath/Mount_Everest_as_seen_from_Drukair2_PLW_edit.jpg", "قله اورست در رشته‌کوه هیمالیا")
        card("هیمالیا", "رشته‌کوه هیمالیا در جنوب آسیا قرار دارد و قله اورست، بلندترین قله جهان، در این رشته‌کوه است.", "⛰️")
    with c2:
        image_block("https://commons.wikimedia.org/wiki/Special:FilePath/Tibetan_Plateau.jpg", "فلات تبت")
        card("فلات تبت", "فلات تبت از بلندترین فلات‌های جهان است و در شمال رشته‌کوه هیمالیا قرار دارد.", "🏞️")
    section_title("سه نوع ناهمواری مهم")
    a,b,c=st.columns(3)
    with a: card("کوهستان‌ها","مانند هیمالیا و قراقروم.","🏔️")
    with b: card("فلات‌ها","مانند فلات ایران، آناتولی و تبت.","⛰️")
    with c: card("جلگه‌ها","زمین‌های هموار و کم‌ارتفاع، مانند جلگه سیبری غربی و جلگه بزرگ چین.","🌾")

# -------------------- Rivers and lakes --------------------
elif page == "🌊 رودها و دریاچه‌ها":
    hero("🌊 رودها و دریاچه‌های آسیا", "رودهای بزرگ، سرچشمه زندگی و کشاورزی")
    r1,r2=st.columns(2)
    with r1:
        image_block("https://commons.wikimedia.org/wiki/Special:FilePath/Yangtze_River_at_the_Three_Gorges.jpg", "رود یانگ‌تسه و منطقه سه‌دره در چین")
        card("رود یانگ‌تسه", "یانگ‌تسه از رودهای بسیار بلند آسیاست و در چین جریان دارد. سد سه‌دره برای تولید برق‌آبی، ذخیره آب و کنترل سیلاب ساخته شده است.", "🚢")
    with r2:
        image_block("https://commons.wikimedia.org/wiki/Special:FilePath/Ganges_river.jpg", "رود گنگ در جنوب آسیا")
        card("رود گنگ", "رود گنگ از هیمالیا سرچشمه می‌گیرد و در زندگی و کشاورزی هند و بنگلادش نقش مهمی دارد.", "🌿")
    st.markdown("### چند رود مهم آسیا")
    df=pd.DataFrame({"رود":["یانگ‌تسه","هوانگ‌هه","گنگ","سند","مکونگ"],"ناحیه":["شرق آسیا","شرق آسیا","جنوب آسیا","جنوب آسیا","جنوب شرقی آسیا"],"اهمیت":["حمل‌ونقل و کشاورزی","کشاورزی و رسوب‌گذاری","کشاورزی و آب‌رسانی","آبیاری","کشاورزی و ماهیگیری"]})
    st.dataframe(df,use_container_width=True,hide_index=True)
    st.caption("طول رودها در منابع مختلف ممکن است اندکی متفاوت گزارش شود.")

# -------------------- Plains and deltas --------------------
elif page == "🌾 جلگه‌ها و دلتـاها":
    hero("🌾 جلگه‌ها و دلتاهای آسیا", "زمین‌های هموار و حاصلخیز در کنار رودهای بزرگ")
    p1,p2=st.columns(2)
    with p1:
        image_block("https://commons.wikimedia.org/wiki/Special:FilePath/West_Siberian_plain.jpg", "چشم‌انداز جلگه سیبری غربی")
        card("جلگه سیبری غربی", "یکی از پهناورترین جلگه‌های آسیاست که در بخش غربی سیبری قرار دارد.", "❄️")
    with p2:
        image_block("https://commons.wikimedia.org/wiki/Special:FilePath/North_China_Plain.jpg", "جلگه شمال چین")
        card("جلگه بزرگ چین", "در شرق آسیا قرار دارد و از جلگه‌های مهم کشاورزی چین است.", "🌾")
    st.markdown("---")
    image_block("https://commons.wikimedia.org/wiki/Special:FilePath/Ganges_Delta_from_space.jpg", "نمایی از دلتای گنگ و براهماپوترا")
    card("دلتا چیست؟", "وقتی رسوبات رودخانه در محل ورود رود به دریا یا دریاچه ته‌نشین می‌شوند، ناحیه‌ای مثلثی‌شکل به نام دلتا تشکیل می‌شود. دلتاها معمولاً حاصلخیز و پرجمعیت‌اند، اما ممکن است در معرض سیل و توفان‌های ساحلی باشند.", "🔺")
    st.info("دلتاهای گنگ و براهماپوترا بخش بزرگی از بنگلادش را دربر می‌گیرند.")

# -------------------- Volcanic islands --------------------
elif page == "🌋 جزایر آتشفشانی":
    hero("🌋 مجمع‌الجزایر آتشفشانی آسیا", "ژاپن، فیلیپین و اندونزی از نواحی فعال آتشفشانی آسیا هستند")
    a,b,c=st.columns(3)
    with a:
        image_block("https://commons.wikimedia.org/wiki/Special:FilePath/MountFuji.jpg","🇯🇵 ژاپن؛ کوه فوجی")
        card("ژاپن","جزایر ژاپن در منطقه‌ای با فعالیت زمین‌ساختی و آتشفشانی قرار دارند.","🗻")
    with b:
        image_block("https://commons.wikimedia.org/wiki/Special:FilePath/Mt._Mayon_Volcano,_Philippines.jpg","🇵🇭 فیلیپین؛ آتشفشان مایون")
        card("فیلیپین","این کشور جزیره‌ای آتشفشان‌های فعال و خاموش متعددی دارد.","🌋")
    with c:
        image_block("https://commons.wikimedia.org/wiki/Special:FilePath/Merapi_and_6_other_Volcanoes_in_Java_Indonesia.jpg","🇮🇩 اندونزی؛ آتشفشان‌های جزیره جاوه")
        card("اندونزی","اندونزی بخشی از کمربند آتش اقیانوس آرام است.","🌋")
    st.warning("در این مناطق زمین‌لرزه، فوران آتشفشان و سونامی از مخاطرات طبیعی مهم هستند.")

# -------------------- Climate and rainfall --------------------
elif page == "🌦️ آب‌وهوا و بارش":
    hero("🌦️ آب‌وهوا و بارش آسیا", "از سرمای سیبری تا گرمای نواحی ساحلی و باران‌های موسمی")
    section_title("🌡️ دما در آسیا")
    t1,t2,t3=st.columns(3)
    with t1:
        image_block("https://commons.wikimedia.org/wiki/Special:FilePath/Yakutsk_in_winter.jpg","❄️ زمستان در سیبری")
        card("شمال آسیا","در سرزمین‌های مجاور قطب شمال در سیبری، هوا در تمام سال سرد است و یخبندان‌های طولانی دیده می‌شود.","❄️")
    with t2:
        image_block("https://commons.wikimedia.org/wiki/Special:FilePath/Gobi_desert_Mongolia.jpg","☀️ نواحی داخلی آسیا")
        card("آسیای مرکزی و داخلی","آب‌وهوای قاره‌ای دارد؛ زمستان‌ها بسیار سرد و تابستان‌ها بسیار گرم و خشک هستند.","☀️")
    with t3:
        image_block("https://commons.wikimedia.org/wiki/Special:FilePath/Taipei_skyline_2020.jpg","🌴 تایوان در شرق آسیا")
        card("نواحی نزدیک دریاها","سرزمین‌های مجاور دریاها، از دریای سرخ تا جزیره تایوان، آب‌وهوای گرم دارند.","🌴")
    st.markdown("---")
    section_title("🌧️ بارش در آسیا")
    x,y=st.columns(2)
    with x:
        image_block("https://commons.wikimedia.org/wiki/Special:FilePath/Rice_terraces_in_Bali.jpg","🌿 آسیای مرطوب؛ شالیزارهای سرسبز")
        card("آسیای مرطوب (سبز)","مشرق، جنوب و جنوب شرقی آسیا در معرض بادهای موسمی قرار دارند. این بادها در اواخر بهار و تابستان از اقیانوس‌ها به خشکی می‌وزند و باران فراوان می‌آورند. کشاورزی به این بارش‌ها وابسته است.","🌧️")
    with y:
        image_block("https://commons.wikimedia.org/wiki/Special:FilePath/Gobi_Desert.jpg","🏜️ آسیای خشک؛ بیابان گُبی")
        card("آسیای خشک","غرب و جنوب غربی آسیا، عربستان، فلات آناتولی، فلات ایران و بخش‌هایی از آسیای مرکزی مانند بیابان گُبی از نواحی خشک آسیا هستند.","🏜️")
    st.warning("بارش کم یا نامنظم به کشاورزان خسارت می‌زند و باران‌های موسمی بسیار شدید ممکن است باعث طغیان رودخانه‌ها و سیل شوند.")

# -------------------- Vegetation --------------------
elif page == "🌳 پوشش گیاهی":
    hero("🌳 پوشش گیاهی آسیا", "پوشش گیاهی با دما و میزان بارش ارتباط دارد")
    v1,v2=st.columns(2)
    with v1:
        image_block("https://commons.wikimedia.org/wiki/Special:FilePath/Taiga_forest_in_Siberia.jpg","جنگل‌های سوزنی‌برگ شمال آسیا")
        card("نواحی سرد","در بخش‌های سرد شمال آسیا، جنگل‌های سوزنی‌برگ و پوشش گیاهی مقاوم به سرما دیده می‌شود.","🌲")
    with v2:
        image_block("https://commons.wikimedia.org/wiki/Special:FilePath/Tropical_rainforest.jpg","جنگل بارانی گرمسیری")
        card("نواحی گرم و پرباران","در بخش‌هایی از جنوب و جنوب شرقی آسیا، جنگل‌های انبوه و گرمسیری رشد می‌کنند.","🌴")
    image_block("https://commons.wikimedia.org/wiki/Special:FilePath/Thar_Desert.jpg","پوشش گیاهی کم‌پشت در نواحی خشک")
    card("نواحی خشک","در بیابان‌ها و مناطق کم‌بارش، گیاهان کم‌آب‌خواه و پراکنده رشد می‌کنند.","🌵")

# -------------------- Gallery --------------------
elif page == "🖼️ گالری تصاویر":
    hero("🖼️ گالری تصویری آسیا", "گشتی کوتاه میان چشم‌اندازهای طبیعی قاره آسیا")
    gallery = [
        ("https://commons.wikimedia.org/wiki/Special:FilePath/Mount_Everest_as_seen_from_Drukair2_PLW_edit.jpg","هیمالیا و اورست"),
        ("https://commons.wikimedia.org/wiki/Special:FilePath/MountFuji.jpg","کوه فوجی در ژاپن"),
        ("https://commons.wikimedia.org/wiki/Special:FilePath/Gobi_Desert.jpg","بیابان گُبی"),
        ("https://commons.wikimedia.org/wiki/Special:FilePath/Yangtze_River_at_the_Three_Gorges.jpg","رود یانگ‌تسه"),
        ("https://commons.wikimedia.org/wiki/Special:FilePath/Rice_terraces_in_Bali.jpg","شالیزارهای جنوب شرق آسیا"),
        ("https://commons.wikimedia.org/wiki/Special:FilePath/Tibetan_Plateau.jpg","فلات تبت")
    ]
    for start in range(0,len(gallery),2):
        c1,c2=st.columns(2)
        for col,item in zip((c1,c2),gallery[start:start+2]):
            with col:
                image_block(item[0],item[1])

# -------------------- Quiz --------------------
elif page == "🧠 آزمون هوشمند":
    hero("🧠 آزمون دانسته‌های آسیا", "به پرسش‌ها پاسخ بده و نتیجه‌ات را ببین")
    questions = [
        ("بزرگ‌ترین قاره جهان کدام است؟",["آفریقا","آسیا","اروپا","استرالیا"],1,"آسیا بزرگ‌ترین قاره جهان از نظر وسعت است."),
        ("بلندترین رشته‌کوه آسیا کدام است؟",["آلپ","اورال","هیمالیا","آند"],2,"رشته‌کوه هیمالیا در جنوب آسیا قرار دارد."),
        ("کدام رود از رودهای بسیار بلند آسیاست؟",["یانگ‌تسه","نیل","آمازون","دانوب"],0,"رود یانگ‌تسه در چین جریان دارد."),
        ("بادهای موسمی در اواخر بهار و تابستان چه اثری دارند؟",["خشکی بیشتر","بارش فراوان","سرمای شدید","بارش برف همیشگی"],1,"بادهای موسمی از اقیانوس‌ها به سوی خشکی می‌وزند و باران می‌آورند."),
        ("کدام ناحیه از آسیا خشک است؟",["جنوب شرقی آسیا","بنگال","بیابان گُبی","سواحل موسمی"],2,"بیابان گُبی از نواحی خشک آسیای مرکزی است."),
        ("دلتا چگونه تشکیل می‌شود؟",["با فوران آتشفشان","با ته‌نشینی رسوبات رود","با ذوب یخچال","با وزش باد"],1,"دلتا از انباشته‌شدن رسوبات رودخانه در دهانه آن تشکیل می‌شود.")
    ]
    if "quiz_answers" not in st.session_state:
        st.session_state.quiz_answers = {}
    if "quiz_submitted" not in st.session_state:
        st.session_state.quiz_submitted = False
    for i,(q,opts,correct,explain) in enumerate(questions):
        st.markdown(f"**{i+1}. {q}**")
        st.session_state.quiz_answers[i] = st.radio(f"پاسخ پرسش {i+1}",opts,key=f"quiz_{i}",index=None,label_visibility="collapsed")
        st.markdown("---")
    if st.button("✅ ثبت پاسخ‌ها و دیدن نتیجه",use_container_width=True):
        st.session_state.quiz_submitted=True
    if st.session_state.quiz_submitted:
        score=0
        for i,(q,opts,correct,explain) in enumerate(questions):
            chosen=st.session_state.quiz_answers.get(i)
            if chosen == opts[correct]:
                score+=1
                st.success(f"پرسش {i+1}: درست! {explain}")
            else:
                st.error(f"پرسش {i+1}: پاسخ درست «{opts[correct]}» است. {explain}")
        st.metric("نتیجه نهایی",f"{score} از {len(questions)}")
        st.progress(score/len(questions))
        if st.button("🔄 شروع دوباره آزمون"):
            st.session_state.quiz_answers={}
            st.session_state.quiz_submitted=False
            st.rerun()

# -------------------- Lesson activities --------------------
elif page == "📝 فعالیت‌های درس":
    hero("📝 فعالیت‌های درس", "تمرین‌های کتاب را مرور کن، پاسخ‌ها را باز کن و نقشه آسیا را بررسی کن")
    st.markdown("""
    <div class="info-card">
      <h3>✨ راهنمای فعالیت‌ها</h3>
      <div>برای دیدن پاسخ هر پرسش، روی عنوان همان فعالیت بزن. پاسخ‌ها به‌صورت جداگانه باز و بسته می‌شوند.</div>
    </div>
    """, unsafe_allow_html=True)

    with st.expander("🌏 فعالیت ۱ | وسعت قاره‌ها را مقایسه کنید", expanded=False):
        st.write("آسیا بزرگ‌ترین قاره جهان است. پس از آن آفریقا، آمریکای شمالی، آمریکای جنوبی، جنوبگان، اروپا و اقیانوسیه قرار دارند. بنابراین آسیا از همه قاره‌ها پهناورتر و اقیانوسیه کوچک‌ترین قاره است.")

    with st.expander("🏝️ فعالیت ۲ | فیلیپین از چند جزیره تشکیل شده است؟", expanded=False):
        st.write("کشور فیلیپین از حدود ۷۶۴۱ جزیره تشکیل شده است.")

    with st.expander("🏔️ فعالیت ۳ | چرا هوای تبت مانند نواحی قطبی و شمال آسیا سرد است؟", expanded=False):
        st.write("زیرا فلات تبت ارتفاع بسیار زیادی از سطح دریا دارد و با افزایش ارتفاع، دمای هوا کاهش می‌یابد.")

    st.markdown("### 🗺️ فعالیت ۴ | نام مکان‌های خواسته‌شده را روی نقشه بنویسید")
    st.write("ابتدا نقشه را با دقت بررسی کن. برای بزرگ‌نمایی، روی تصویر کلیک کن. سپس پاسخ‌ها را از فهرست زیر باز کن.")
    map_path = Path("assets/asia_activity_map.webp")
    if map_path.exists():
        st.image(str(map_path), caption="نقشه فعالیت شماره ۴ کتاب مطالعات اجتماعی هشتم", use_container_width=True)
    else:
        st.warning("تصویر نقشه در پوشه assets پیدا نشد. فایل asia_activity_map.webp را در این پوشه قرار بده.")

    with st.expander("✅ پاسخ راهنمای نام‌گذاری نقشه", expanded=False):
        st.markdown("""
        1. **اقیانوس‌های اطراف آسیا:** اقیانوس منجمد شمالی، اقیانوس آرام و اقیانوس هند.
        2. **دریاها و خلیج‌ها:** دریای مدیترانه، دریای سیاه، دریای خزر، دریای سرخ و خلیج فارس.
        3. **رشته‌کوه جداکننده آسیا و اروپا:** رشته‌کوه اورال.
        4. **فلات‌های بلند از مغرب به مشرق:** فلات آناتولی، فلات ایران و فلات تبت.
        5. **رشته‌کوه و بلندترین قله آسیا:** رشته‌کوه هیمالیا و قله اورست.
        6. **دو شبه‌جزیره وسیع آسیا:** شبه‌جزیره عربستان و شبه‌قاره هند.
        7. **دلتای بنگال:** در جنوب بنگلادش، در محل پیوستن رودهای گنگ و براهماپوترا به خلیج بنگال.
        8. **رودهای مهم آسیا:** از جمله دجله، فرات، سند، گنگ، براهماپوترا، یانگ‌تسه و هوانگ‌هه.
        """)
        st.caption("این فهرست راهنمای نوشتن نام‌هاست؛ جای دقیق هر نام را با توجه به محل آن روی نقشه مشخص کن.")

    with st.expander("🎨 فعالیت ۴ | رنگ‌آمیزی نقشه", expanded=False):
        st.write("نقشه را می‌توانی پس از چاپ، با رنگ‌های دلخواه رنگ‌آمیزی کنی. برای خوانایی بهتر، برای خشکی‌ها و آب‌ها از دو رنگ متفاوت استفاده کن.")

    with st.expander("🌧️ فعالیت ۵ | بادهای موسمی از سمت کدام اقیانوس‌ها به مشرق و جنوب شرقی آسیا می‌وزند؟", expanded=False):
        st.write("بادهای موسمی از سمت اقیانوس هند و اقیانوس آرام به سوی مشرق و جنوب شرقی آسیا می‌وزند.")

    with st.expander("⛰️ فعالیت ۶ | چرا بادهای موسمی نمی‌توانند به آسیای مرکزی و بیابان گُبی نفوذ کنند؟", expanded=False):
        st.write("رشته‌کوه‌های بلند، به‌ویژه هیمالیا و ناهمواری‌های مرتفع، مانع نفوذ هوای مرطوب موسمی به بخش‌های داخلی آسیا می‌شوند.")

    with st.expander("☀️ فعالیت ۷ | چرا سرزمین‌های جنوب آسیا در بیشتر مواقع سال آب‌وهوای گرم دارند؟", expanded=False):
        st.write("زیرا این سرزمین‌ها به خط استوا نزدیک‌اند و بخش زیادی از آن‌ها در محدوده نواحی گرمسیری قرار دارد.")

    with st.expander("🇮🇷 فعالیت ۸ | وزش کدام‌یک از بادها کشور ما را تحت تأثیر قرار می‌دهد؟", expanded=False):
        st.write("بادهای موسمی اقیانوس هند بر بخش‌هایی از جنوب شرقی ایران، به‌ویژه سیستان و بلوچستان، اثر می‌گذارند.")

    st.markdown("---")
    st.markdown("""
    <div class="sticker-cloud">
      <span>🌏</span><span>🧭</span><span>🦋</span><span>✨</span><span>🏝️</span><span>🌊</span><span>🌸</span>
    </div>
    """, unsafe_allow_html=True)

# -------------------- Glossary --------------------
elif page == "📚 واژه‌نامه و نکته‌ها":
    hero("📚 واژه‌نامه و نکته‌های مهم", "مرور سریع اصطلاحات درس ویژگی‌های طبیعی آسیا")
    terms = [
        ("فلات","سرزمین نسبتاً هموار و مرتفع."),
        ("جلگه","سرزمین هموار و کم‌ارتفاع."),
        ("دلتا","ناحیه‌ای که بر اثر ته‌نشینی رسوبات رود در دهانه آن پدید می‌آید."),
        ("باد موسمی","بادی فصلی که جهت وزش آن در فصل‌های مختلف تغییر می‌کند."),
        ("آب‌وهوای قاره‌ای","آب‌وهوایی با تفاوت زیاد دمای زمستان و تابستان."),
        ("مجمع‌الجزایر","گروهی از جزیره‌ها که در نزدیکی یکدیگر قرار دارند.")
    ]
    for term,definition in terms:
        with st.expander(term):
            st.write(definition)
    st.markdown("### ⭐ نکته‌های امتحانی")
    card("بارش موسمی","بارش موسمی برای کشاورزی جنوب و جنوب شرقی آسیا اهمیت زیادی دارد؛ بارش شدید آن می‌تواند سیل ایجاد کند.","🌧️")
    card("ناهمواری‌ها","آسیا دارای کوهستان‌های بلند، فلات‌های مرتفع و جلگه‌های وسیع است.","🏔️")
    card("تنوع آب‌وهوا","گستردگی آسیا از شمال تا جنوب باعث تفاوت زیاد دما و بارش می‌شود.","🌦️")

st.markdown("---")
st.markdown("<div style='text-align:center;color:#64838a;padding:8px'>🌏 ساخته‌شده برای یادگیری تعاملی درس جغرافیای آسیا | نسخه آموزشی</div>", unsafe_allow_html=True)
