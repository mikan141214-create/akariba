import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import plotly.graph_objects as go

st.set_page_config(page_title="個人ダッシュボード", page_icon="👤", layout="wide")

# サンプルデータ（実際はデータベースから取得）
if 'user_data' not in st.session_state:
    st.session_state.user_data = {
        'name': '山田太郎',
        'age': 48,
        'position': '事業責任者',
        'interview_completed': True,
        'cards_count': 3,
        'offers_count': 5
    }

if 'experience_cards' not in st.session_state:
    st.session_state.experience_cards = [
        {
            'id': 1,
            'title': '新規事業立ち上げとゼロイチフェーズの乗り越え',
            'date': '2018-2020',
            'context': '既存事業の成長鈍化を背景に、社内で初のサブスクリプションモデルを導入',
            'decision_pattern': '高リスク・高速判断型',
            'reproducibility': '環境：成長期企業、役割：事業責任者、裁量：予算3000万円',
            'strength': '不確実性の高い状況での意思決定',
            'limitation': '安定運用フェーズでは力を発揮しにくい',
            'visibility': '限定公開'
        },
        {
            'id': 2,
            'title': '組織再編における50名規模のチームマネジメント',
            'date': '2020-2022',
            'context': 'M&A後の組織統合で、異なる文化を持つチームの融合を実現',
            'decision_pattern': '合意形成重視・段階的判断型',
            'reproducibility': '環境：変革期組織、役割：部門長、裁量：人事権あり',
            'strength': 'ステークホルダー調整と合意形成',
            'limitation': 'トップダウンが求められる局面では遅くなる',
            'visibility': '限定公開'
        },
        {
            'id': 3,
            'title': '赤字事業の黒字化とターンアラウンド',
            'date': '2015-2017',
            'context': '3期連続赤字の事業部を2年で黒字化、売上を150%に成長',
            'decision_pattern': 'データドリブン・計画的判断型',
            'reproducibility': '環境：成熟期事業、役割：事業部長、裁量：コスト削減権限',
            'strength': '数値分析に基づく改善施策の実行',
            'limitation': '創造的破壊が必要な場面では保守的になりがち',
            'visibility': '公開'
        }
    ]

if 'interviews' not in st.session_state:
    st.session_state.interviews = [
        {
            'date': datetime.now() + timedelta(days=7),
            'interviewer': '佐藤花子',
            'status': '予定',
            'type': '追加インタビュー'
        }
    ]

if 'offers' not in st.session_state:
    st.session_state.offers = [
        {
            'company': '株式会社イノベーション',
            'position': '新規事業部長',
            'type': 'プロジェクト参画',
            'date': datetime.now() - timedelta(days=2),
            'status': '未読',
            'match_reason': 'あなたの「新規事業立ち上げ」の経験が、当社の新規SaaS事業立ち上げフェーズと高い親和性があります'
        },
        {
            'company': 'グロース株式会社',
            'position': '事業戦略アドバイザー',
            'type': '副業',
            'date': datetime.now() - timedelta(days=5),
            'status': '既読',
            'match_reason': '組織再編とチームマネジメントの経験が、当社のM&A後統合プロジェクトに活かせます'
        }
    ]

# ヘッダー
st.title("👤 個人ダッシュボード")
st.markdown(f"ようこそ、**{st.session_state.user_data['name']}** さん")

# サマリーメトリクス
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Experience Cards", st.session_state.user_data['cards_count'], help="あなたの経験資産の数")
with col2:
    st.metric("受信オファー", st.session_state.user_data['offers_count'], "+2", help="未読2件を含む")
with col3:
    interview_status = "完了" if st.session_state.user_data['interview_completed'] else "未完了"
    st.metric("インタビュー状況", interview_status)
with col4:
    st.metric("プロフィール公開度", "80%", help="公開範囲の割合")

st.markdown("---")

# メインコンテンツ
tab1, tab2, tab3, tab4 = st.tabs(["📊 強みマップ", "📇 Experience Cards", "📅 インタビュー管理", "💼 オファー管理"])

with tab1:
    st.subheader("あなたの強みと特性")

    col1, col2 = st.columns([2, 1])

    with col1:
        # レーダーチャート
        categories = ['判断速度', 'リスク許容', '合意形成', 'データ分析', '創造性', '実行力']
        values = [85, 70, 90, 88, 65, 82]

        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=categories,
            fill='toself',
            name='あなたの特性'
        ))
        fig.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
            showlegend=False,
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("### 経験ポートフォリオ")
        st.markdown("""
        **得意な状況:**
        - 新規事業・ゼロイチフェーズ
        - 組織変革・チーム統合
        - データに基づく改善

        **活かせる環境:**
        - 成長期企業
        - 変革期の組織
        - 裁量のある役割
        """)

    st.markdown("---")

    # 次に活きる役割レコメンド
    st.subheader("💡 あなたに適した次の役割")

    rec_col1, rec_col2, rec_col3 = st.columns(3)

    with rec_col1:
        st.markdown("#### 🎯 新規事業責任者")
        st.progress(0.95)
        st.caption("適合度: 95% - あなたの強みが最も活きます")

    with rec_col2:
        st.markdown("#### 🔄 組織変革リーダー")
        st.progress(0.88)
        st.caption("適合度: 88% - 合意形成力が評価されます")

    with rec_col3:
        st.markdown("#### 📈 ターンアラウンド責任者")
        st.progress(0.82)
        st.caption("適合度: 82% - データ分析力が活きます")

with tab2:
    st.subheader("あなたのExperience Cards")

    for card in st.session_state.experience_cards:
        with st.expander(f"📇 {card['title']} ({card['date']})", expanded=False):
            col1, col2 = st.columns([3, 1])

            with col1:
                st.markdown(f"**文脈**")
                st.write(card['context'])

                st.markdown(f"**判断特性**")
                st.info(card['decision_pattern'])

                st.markdown(f"**再現条件**")
                st.write(card['reproducibility'])

                col_a, col_b = st.columns(2)
                with col_a:
                    st.markdown(f"**強みの使い所**")
                    st.success(card['strength'])
                with col_b:
                    st.markdown(f"**使えない所**")
                    st.warning(card['limitation'])

            with col2:
                st.markdown(f"**公開設定**")
                visibility_options = ['非公開', '限定公開', '公開']
                current_index = visibility_options.index(card['visibility'])
                new_visibility = st.selectbox(
                    "公開範囲",
                    visibility_options,
                    index=current_index,
                    key=f"visibility_{card['id']}"
                )

                if st.button("編集", key=f"edit_{card['id']}"):
                    st.info("編集機能は今後実装予定です")

                if st.button("更新申請", key=f"update_{card['id']}"):
                    st.success("インタビュアーに更新を申請しました")

    st.markdown("---")
    if st.button("➕ 新しい経験を追加"):
        st.info("追加インタビューを予約してください")

with tab3:
    st.subheader("インタビュー管理")

    st.markdown("### 📅 予定されているインタビュー")
    for interview in st.session_state.interviews:
        col1, col2, col3, col4 = st.columns([2, 2, 1, 1])
        with col1:
            st.write(f"**日時:** {interview['date'].strftime('%Y年%m月%d日 %H:%M')}")
        with col2:
            st.write(f"**インタビュアー:** {interview['interviewer']}")
        with col3:
            st.write(f"**種別:** {interview['type']}")
        with col4:
            if st.button("変更", key=f"reschedule_{interview['date']}"):
                st.info("日程変更機能は今後実装予定です")

    st.markdown("---")

    st.markdown("### 新規インタビュー予約")
    col1, col2 = st.columns(2)

    with col1:
        interview_type = st.selectbox(
            "インタビュー種別",
            ["初回インタビュー", "追加インタビュー", "更新インタビュー"]
        )
        interview_date = st.date_input("希望日")

    with col2:
        interview_time = st.time_input("希望時間")
        interviewer_pref = st.selectbox(
            "インタビュアー希望",
            ["指定なし", "佐藤花子", "鈴木一郎", "田中美咲"]
        )

    interview_notes = st.text_area("備考・要望")

    if st.button("予約する", type="primary"):
        st.success("インタビューの予約を受け付けました。担当者から確認の連絡があります。")

with tab4:
    st.subheader("オファー管理")

    # フィルター
    filter_col1, filter_col2 = st.columns([1, 3])
    with filter_col1:
        filter_type = st.multiselect(
            "種別でフィルター",
            ["転職", "副業", "プロジェクト参画", "メンタリング"],
            default=[]
        )
    with filter_col2:
        filter_status = st.multiselect(
            "ステータスでフィルター",
            ["未読", "既読", "検討中", "辞退", "受諾"],
            default=[]
        )

    st.markdown("---")

    # オファー一覧
    for i, offer in enumerate(st.session_state.offers):
        # フィルター適用
        if filter_type and offer['type'] not in filter_type:
            continue
        if filter_status and offer['status'] not in filter_status:
            continue

        with st.container():
            col1, col2 = st.columns([3, 1])

            with col1:
                status_icon = "🔴" if offer['status'] == "未読" else "🟢"
                st.markdown(f"### {status_icon} {offer['company']}")
                st.markdown(f"**ポジション:** {offer['position']}")
                st.markdown(f"**種別:** {offer['type']}")
                st.caption(f"受信日: {offer['date'].strftime('%Y年%m月%d日')}")

                st.markdown("**マッチング理由:**")
                st.info(offer['match_reason'])

            with col2:
                st.markdown(f"**ステータス**")
                st.write(offer['status'])

                if st.button("詳細を見る", key=f"view_{i}"):
                    st.info("詳細表示機能は今後実装予定です")

                action_col1, action_col2 = st.columns(2)
                with action_col1:
                    if st.button("✅", key=f"accept_{i}", help="検討する"):
                        st.success("検討中に設定しました")
                with action_col2:
                    if st.button("❌", key=f"decline_{i}", help="辞退する"):
                        st.warning("辞退しました")

            st.markdown("---")

# サイドバー
with st.sidebar:
    st.markdown("### 📊 あなたの統計")

    st.metric("総閲覧数", "248", "+12")
    st.caption("あなたのプロフィールが閲覧された回数")

    st.metric("マッチ度平均", "87%")
    st.caption("受信したオファーとの平均適合度")

    st.markdown("---")

    st.markdown("### 🎯 次のステップ")
    st.markdown("""
    1. 未読オファーを確認
    2. Experience Cardの公開範囲を確認
    3. 強みマップを更新
    """)

    st.markdown("---")

    st.markdown("### 💡 ヒント")
    st.info("Experience Cardを定期的に更新することで、より精度の高いマッチングが可能になります")
