import streamlit as st
import streamlit.components.v1 as components
import random

try:
    from streamlit_drawable_canvas import st_canvas
    HAS_CANVAS = True
except ImportError:
    HAS_CANVAS = False

# --- 頁面基本設定 ---
st.set_page_config(page_title="幼兒英語資源庫 | Tiếng Anh cho bé", page_icon="🌟", layout="centered")

# --- 資料區 ---
alphabetData = [
    {'letter': 'A', 'word': 'Apple', 'emoji': '🍎'}, {'letter': 'B', 'word': 'Bear', 'emoji': '🐻'},
    {'letter': 'C', 'word': 'Cat', 'emoji': '🐱'}, {'letter': 'D', 'word': 'Dog', 'emoji': '🐶'},
    {'letter': 'E', 'word': 'Elephant', 'emoji': '🐘'}, {'letter': 'F', 'word': 'Frog', 'emoji': '🐸'},
    {'letter': 'G', 'word': 'Grape', 'emoji': '🍇'}, {'letter': 'H', 'word': 'Horse', 'emoji': '🐴'},
    {'letter': 'I', 'word': 'Ice Cream', 'emoji': '🍦'}, {'letter': 'J', 'word': 'Juice', 'emoji': '🧃'},
    {'letter': 'K', 'word': 'Kangaroo', 'emoji': '🦘'}, {'letter': 'L', 'word': 'Lion', 'emoji': '🦁'},
    {'letter': 'M', 'word': 'Monkey', 'emoji': '🐒'}, {'letter': 'N', 'word': 'Nest', 'emoji': '🪹'},
    {'letter': 'O', 'word': 'Octopus', 'emoji': '🐙'}, {'letter': 'P', 'word': 'Pig', 'emoji': '🐷'},
    {'letter': 'Q', 'word': 'Queen', 'emoji': '👸'}, {'letter': 'R', 'word': 'Rabbit', 'emoji': '🐰'},
    {'letter': 'S', 'word': 'Sun', 'emoji': '☀️'}, {'letter': 'T', 'word': 'Tiger', 'emoji': '🐯'},
    {'letter': 'U', 'word': 'Umbrella', 'emoji': '☂️'}, {'letter': 'V', 'word': 'Violin', 'emoji': '🎻'},
    {'letter': 'W', 'word': 'Watermelon', 'emoji': '🍉'}, {'letter': 'X', 'word': 'X-ray', 'emoji': '🩻'},
    {'letter': 'Y', 'word': 'Yoyo', 'emoji': '🪀'}, {'letter': 'Z', 'word': 'Zebra', 'emoji': '🦓'}
]

t = {
    'zh': {
        'title': '🌟 幼兒英語資源庫', 'welcome': '歡迎來到英語樂園！', 'subtitle': '請從左側選單選擇一個遊戲開始吧！',
        'menu1': '🔤 ABC 發音字卡', 'menu2': '🎯 找找看遊戲', 'menu3': '🎨 創意塗鴉板',
        'listenCard': '點擊下方的按鈕聽聽看怎麼唸！', 'score': '目前得分', 'listenAgain': '🔊 聽題目',
        'correct': '✅ 答對了！太棒了！', 'wrong': '❌ 哎呀，再試一次！', 'switchLang': '🇻🇳 切換為越南文 (Tiếng Việt)',
        'sidebarTitle': '選單', 'gameQuestion': '請問哪一個是... ', 'drawTitle': '🎨 畫畫與練習'
    },
    'vi': {
        'title': '🌟 Tiếng Anh cho bé', 'welcome': 'Chào mừng đến với Vui học tiếng Anh!', 'subtitle': 'Hãy chọn một trò chơi ở menu bên trái để bắt đầu!',
        'menu1': '🔤 Thẻ phát âm ABC', 'menu2': '🎯 Trò chơi tìm hình', 'menu3': '🎨 Bảng vẽ sáng tạo',
        'listenCard': 'Bấm vào nút bên dưới để nghe cách đọc nhé!', 'score': 'Điểm', 'listenAgain': '🔊 Nghe lại',
        'correct': '✅ Đúng rồi! Giỏi quá!', 'wrong': '❌ Ôi, thử lại nhé!', 'switchLang': '🇹🇼 切換為中文',
        'sidebarTitle': 'Menu', 'gameQuestion': 'Đâu là hình... ', 'drawTitle': '🎨 Vẽ và thực hành'
    }
}

# --- 語音功能 (透過 JS 呼叫瀏覽器語音) ---
def speak(text):
    js = f"""
    <script>
        var msg = new SpeechSynthesisUtterance('{text}');
        msg.lang = 'en-US';
        msg.rate = 0.8;
        window.parent.speechSynthesis.speak(msg);
    </script>
    """
    components.html(js, height=0, width=0)

# --- 狀態管理 ---
if 'lang' not in st.session_state: st.session_state.lang = 'zh'
if 'score' not in st.session_state: st.session_state.score = 0
if 'game_question' not in st.session_state: st.session_state.game_question = None
if 'game_options' not in st.session_state: st.session_state.game_options = []
if 'feedback' not in st.session_state: st.session_state.feedback = ""

def toggle_lang():
    st.session_state.lang = 'vi' if st.session_state.lang == 'zh' else 'zh'

# --- 側邊欄導覽 ---
lang = st.session_state.lang
with st.sidebar:
    st.title(t[lang]['sidebarTitle'])
    st.button(t[lang]['switchLang'], on_click=toggle_lang, use_container_width=True)
    st.divider()
    view = st.radio("選擇功能 / Chọn chức năng:", [t[lang]['menu1'], t[lang]['menu2'], t[lang]['menu3']])

# --- 主畫面顯示 ---
st.title(t[lang]['title'])

# 1. 發音字卡
if view == t[lang]['menu1']:
    st.info(t[lang]['listenCard'])
    
    # 建立 3 欄的網格
    cols = st.columns(3)
    for index, item in enumerate(alphabetData):
        col = cols[index % 3]
        with col:
            # 點擊按鈕時發音
            if st.button(f"{item['emoji']} {item['letter']}\n{item['word']}", key=item['letter'], use_container_width=True):
                speak(item['word'])

# 2. 找找看遊戲
elif view == t[lang]['menu2']:
    st.markdown(f"### {t[lang]['score']}: {st.session_state.score} 🌟")
    
    # 產生新題目
    if st.button("🔄 產生新題目 / Câu hỏi mới") or st.session_state.game_question is None:
        answer = random.choice(alphabetData)
        others = [x for x in alphabetData if x['letter'] != answer['letter']]
        distractors = random.sample(others, 2)
        options = [answer] + distractors
        random.shuffle(options)
        
        st.session_state.game_question = answer
        st.session_state.game_options = options
        st.session_state.feedback = ""
        speak(f"Where is the {answer['word']}?")
        st.rerun()

    question = st.session_state.game_question
    st.markdown(f"### {t[lang]['gameQuestion']} **<span style='color:blue;'>{question['word']}</span>** ?", unsafe_allow_html=True)
    
    if st.button(t[lang]['listenAgain']):
        speak(f"Where is the {question['word']}?")

    if st.session_state.feedback:
        if "✅" in st.session_state.feedback:
            st.success(st.session_state.feedback)
        else:
            st.error(st.session_state.feedback)

    cols = st.columns(3)
    for idx, opt in enumerate(st.session_state.game_options):
        with cols[idx]:
            if st.button(opt['emoji'], key=f"opt_{idx}", use_container_width=True):
                if opt['letter'] == question['letter']:
                    st.session_state.feedback = t[lang]['correct']
                    st.session_state.score += 1
                    speak(f"Great job! It's a {opt['word']}!")
                else:
                    st.session_state.feedback = t[lang]['wrong']
                    speak(f"Oops, that's a {opt['word']}. Try again!")
                st.rerun()

# 3. 塗鴉板
elif view == t[lang]['menu3']:
    st.markdown(f"### {t[lang]['drawTitle']}")
    if HAS_CANVAS:
        st_canvas(
            fill_color="rgba(255, 165, 0, 0.3)",
            stroke_width=5,
            stroke_color="#000000",
            background_color="#EEEEEE",
            height=400,
            width=600,
            drawing_mode="freedraw",
            key="canvas",
        )
        st.caption("可以在這裡畫畫練習！(您可以對著畫布按右鍵另存圖片，就等同於列印學習單喔)")
    else:
        st.warning("請安裝 streamlit-drawable-canvas 以啟用塗鴉板功能。(pip install streamlit-drawable-canvas)")
