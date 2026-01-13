import streamlit as st

# ページ設定
st.set_page_config(
    page_title="Experience Ledger",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# カスタムCSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .feature-box {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# ヘッダー
st.markdown('<div class="main-header">Experience Ledger</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">人の経験を"資産"として蓄積・証明・流通させ、人生と組織の可能性を最大化する</div>', unsafe_allow_html=True)

# プロダクトビジョン
st.markdown("---")
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown('<div class="feature-box">', unsafe_allow_html=True)
    st.markdown("### 🎯 解決する課題")
    st.markdown("""
    - ミドル層の経験が市場で正しく評価されない
    - 職務経歴書では「判断力・再現性・文脈」が伝わらない
    - 企業側も「誰をどこで活かせるか」を深く理解できない
    """)
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="feature-box">', unsafe_allow_html=True)
    st.markdown("### 💡 コア思想")
    st.markdown("""
    - 経験は「消費されるもの」ではなく「複利で増える資産」
    - マッチングはスキルではなく文脈と判断
    - 人を「点」ではなく「物語」で見る
    """)
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="feature-box">', unsafe_allow_html=True)
    st.markdown("### 👥 ターゲット")
    st.markdown("""
    - 40〜55歳の管理職・事業責任者
    - 「このままでいいのか」と考える層
    - 成長フェーズの企業
    """)
    st.markdown('</div>', unsafe_allow_html=True)

# ユーザーフロー
st.markdown("---")
st.markdown("## 📋 サービスの流れ")

flow_cols = st.columns(5)
steps = [
    ("1️⃣", "ディープ\nインタビュー", "90-120分の\n深掘り対話"),
    ("2️⃣", "経験の\n構造化", "判断特性・再現条件\nの分析"),
    ("3️⃣", "Experience\nCard作成", "あなたの経験資産\nをカード化"),
    ("4️⃣", "価値の\n可視化", "強みマップ・\nポートフォリオ"),
    ("5️⃣", "機会との\n接続", "転職・副業・\nプロジェクト参画")
]

for col, (icon, title, desc) in zip(flow_cols, steps):
    with col:
        st.markdown(f"### {icon}")
        st.markdown(f"**{title}**")
        st.caption(desc)

# 機能紹介
st.markdown("---")
st.markdown("## 🚀 主な機能")

tab1, tab2, tab3 = st.tabs(["個人向け機能", "企業向け機能", "管理者機能"])

with tab1:
    st.markdown("""
    ### 個人の方へ

    - **インタビュー予約・管理**: 認定インタビュアーとの面談予約
    - **Experience Card閲覧**: あなたの経験資産を可視化
    - **公開範囲設定**: 情報の開示レベルを自由にコントロール
    - **機会オファー管理**: 企業やプロジェクトからのオファー管理
    - **成長ログ更新**: 新しい経験を継続的に追加
    """)

with tab2:
    st.markdown("""
    ### 企業の方へ

    - **深掘り検索**: スキルではなく文脈ベースでの候補者検索
    - **候補者比較**: 履歴書に依存しない経験の比較
    - **オファー作成**: 適切な候補者へのオファー送信
    - **プロジェクト登録**: 求める経験・文脈の明確化
    """)

with tab3:
    st.markdown("""
    ### 管理者向け

    - **インタビュアー管理**: 認定インタビュアーの登録・評価
    - **編集レビュー**: Experience Cardの品質管理
    - **品質スコア**: インタビューと編集の品質評価
    - **マッチング精度分析**: システムの改善・最適化
    """)

# 価格プラン
st.markdown("---")
st.markdown("## 💰 料金プラン")

price_col1, price_col2 = st.columns(2)

with price_col1:
    st.markdown('<div class="feature-box">', unsafe_allow_html=True)
    st.markdown("### 個人向け")
    st.markdown("""
    - **初回インタビュー＋編集**: 10〜30万円
    - **月額利用**: 1,500〜3,000円

    まずは人生の棚卸しから始めましょう
    """)
    st.markdown('</div>', unsafe_allow_html=True)

with price_col2:
    st.markdown('<div class="feature-box">', unsafe_allow_html=True)
    st.markdown("### 企業向け")
    st.markdown("""
    - **年間利用**: 300万円〜
    - **プロジェクト単位課金**: 個別見積
    - **マッチング手数料**: 10〜30%

    人材の可能性を最大限に活かす
    """)
    st.markdown('</div>', unsafe_allow_html=True)

# フッター
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem;'>
    <h3>人は年齢で劣化しない。</h3>
    <p>経験を"編集できない社会"が、人を劣化させている。</p>
    <p>このプロダクトは転職を促すものではなく、<br>「人生を続けやすくするインフラ」です。</p>
</div>
""", unsafe_allow_html=True)

# サイドバー
with st.sidebar:
    st.markdown("### ナビゲーション")
    st.markdown("""
    左側のメニューから各ページにアクセスできます:

    - 🏠 ホーム（このページ）
    - 👤 個人ダッシュボード
    - 🏢 企業検索
    - ⚙️ 管理者パネル
    """)

    st.markdown("---")
    st.markdown("### お知らせ")
    st.info("現在MVP（最小実用製品）フェーズです")

    st.markdown("---")
    st.markdown("### サポート")
    st.markdown("ご質問・お問い合わせはこちら")
    st.text_input("メールアドレス", key="contact_email")
    st.text_area("メッセージ", key="contact_message")
    if st.button("送信", key="contact_submit"):
        st.success("お問い合わせありがとうございます！")
