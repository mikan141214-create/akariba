import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="企業検索", page_icon="🏢", layout="wide")

# サンプル候補者データ
if 'candidates' not in st.session_state:
    st.session_state.candidates = [
        {
            'id': 1,
            'name': '山田太郎',
            'age': 48,
            'current_position': '事業責任者',
            'experience_cards': 3,
            'match_score': 95,
            'strengths': ['新規事業立ち上げ', '組織変革', 'データ分析'],
            'contexts': ['ゼロイチフェーズ', 'M&A後統合', 'ターンアラウンド'],
            'decision_style': '高リスク・高速判断型',
            'key_experience': '新規事業立ち上げとゼロイチフェーズの乗り越え',
            'why_match': '新規SaaS事業の立ち上げ経験が、貴社のDX推進プロジェクトと高い親和性'
        },
        {
            'id': 2,
            'name': '佐藤花子',
            'age': 52,
            'current_position': 'プロダクトマネージャー',
            'experience_cards': 4,
            'match_score': 88,
            'strengths': ['プロダクト戦略', 'グロースハック', 'ユーザー理解'],
            'contexts': ['スタートアップ', 'グロース期', 'ピボット経験'],
            'decision_style': '合意形成重視・段階的判断型',
            'key_experience': 'BtoC SaaSの0→1→10フェーズ全て経験',
            'why_match': 'ユーザー起点のプロダクト開発手法が、貴社の新サービス開発に活きる'
        },
        {
            'id': 3,
            'name': '鈴木一郎',
            'age': 45,
            'current_position': '技術部長',
            'experience_cards': 2,
            'match_score': 82,
            'strengths': ['システムアーキテクチャ', 'レガシー刷新', 'チーム育成'],
            'contexts': ['大規模システム', '技術的負債解消', 'マイグレーション'],
            'decision_style': 'データドリブン・計画的判断型',
            'key_experience': 'レガシーシステムのモダナイゼーション成功',
            'why_match': '技術的負債の解消経験が、貴社の基盤刷新プロジェクトに直結'
        },
        {
            'id': 4,
            'name': '田中美咲',
            'age': 43,
            'current_position': 'マーケティング責任者',
            'experience_cards': 3,
            'match_score': 79,
            'strengths': ['ブランド戦略', 'デジタルマーケティング', 'グロース施策'],
            'contexts': ['BtoB マーケ', 'リブランディング', 'MAR-TECH導入'],
            'decision_style': '仮説検証型・高速PDCA',
            'key_experience': 'BtoB企業のブランド再構築とリード創出2倍化',
            'why_match': 'BtoB マーケの深い理解が、貴社の事業拡大に貢献'
        }
    ]

if 'projects' not in st.session_state:
    st.session_state.projects = []

# ヘッダー
st.title("🏢 企業向け人材検索")
st.markdown("文脈と判断特性で、本当に必要な人材を見つける")

# タブ
tab1, tab2, tab3 = st.tabs(["🔍 候補者検索", "📋 プロジェクト管理", "📊 分析・レポート"])

with tab1:
    st.subheader("文脈ベースで候補者を検索")

    # 検索フィルター
    with st.expander("🎯 検索条件を設定", expanded=True):
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("### 求める経験文脈")
            context_options = [
                "新規事業立ち上げ",
                "組織変革・再編",
                "ターンアラウンド",
                "M&A・PMI",
                "グロースフェーズ",
                "レガシー刷新",
                "ピボット経験"
            ]
            selected_contexts = st.multiselect(
                "経験文脈（複数選択可）",
                context_options,
                default=["新規事業立ち上げ"]
            )

        with col2:
            st.markdown("### 判断特性")
            decision_styles = [
                "高リスク・高速判断型",
                "合意形成重視・段階的判断型",
                "データドリブン・計画的判断型",
                "仮説検証型・高速PDCA"
            ]
            selected_decision = st.multiselect(
                "判断スタイル（複数選択可）",
                decision_styles
            )

        with col3:
            st.markdown("### その他条件")
            age_range = st.slider("年齢", 30, 60, (40, 55))
            min_experience_cards = st.number_input("最小Experience Card数", 1, 10, 2)

        # 強み・スキル検索
        st.markdown("### 求める強み・専門性")
        strength_input = st.text_input(
            "キーワードで検索（例: プロダクト戦略, データ分析, 組織変革）",
            placeholder="カンマ区切りで複数入力可能"
        )

        # プロジェクト詳細
        st.markdown("### プロジェクト詳細（オプション）")
        col_a, col_b = st.columns(2)
        with col_a:
            project_phase = st.selectbox(
                "フェーズ",
                ["未選択", "立ち上げ", "グロース", "変革期", "安定運用"]
            )
        with col_b:
            team_size = st.selectbox(
                "チーム規模",
                ["未選択", "〜10名", "10〜30名", "30〜50名", "50名〜"]
            )

    # 検索実行
    if st.button("🔍 検索", type="primary"):
        st.session_state.search_executed = True
    else:
        if 'search_executed' not in st.session_state:
            st.session_state.search_executed = False

    if st.session_state.search_executed:
        st.markdown("---")
        st.markdown("### 検索結果")

        # 結果の並び替え
        sort_col1, sort_col2 = st.columns([3, 1])
        with sort_col2:
            sort_by = st.selectbox("並び替え", ["適合度順", "経験数順", "年齢順"])

        # 候補者カード表示
        for candidate in st.session_state.candidates:
            with st.container():
                col1, col2, col3 = st.columns([2, 2, 1])

                with col1:
                    st.markdown(f"### {candidate['name']} ({candidate['age']}歳)")
                    st.markdown(f"**現職:** {candidate['current_position']}")
                    st.markdown(f"**Experience Cards:** {candidate['experience_cards']}件")

                    st.markdown("**強み:**")
                    strengths_badges = " ".join([f"`{s}`" for s in candidate['strengths']])
                    st.markdown(strengths_badges)

                    st.markdown("**経験文脈:**")
                    contexts_badges = " ".join([f"`{c}`" for c in candidate['contexts']])
                    st.markdown(contexts_badges)

                with col2:
                    st.markdown(f"**判断特性**")
                    st.info(candidate['decision_style'])

                    st.markdown(f"**代表的な経験**")
                    st.write(candidate['key_experience'])

                    st.markdown(f"**なぜマッチするか**")
                    st.success(candidate['why_match'])

                with col3:
                    st.markdown("**適合度**")
                    st.metric("", f"{candidate['match_score']}%")

                    # 円グラフで適合度を視覚化
                    fig = go.Figure(data=[go.Pie(
                        values=[candidate['match_score'], 100-candidate['match_score']],
                        hole=.7,
                        marker_colors=['#1f77b4', '#e0e0e0'],
                        showlegend=False,
                        textinfo='none'
                    )])
                    fig.update_layout(
                        height=120,
                        margin=dict(l=0, r=0, t=0, b=0),
                        annotations=[dict(text=f"{candidate['match_score']}%", x=0.5, y=0.5, font_size=20, showarrow=False)]
                    )
                    st.plotly_chart(fig, use_container_width=True)

                    if st.button("詳細を見る", key=f"detail_{candidate['id']}"):
                        st.session_state.selected_candidate = candidate['id']
                        st.info("詳細表示機能は今後実装予定です")

                    if st.button("オファー", key=f"offer_{candidate['id']}", type="primary"):
                        st.success(f"{candidate['name']}さんにオファーを送信しました")

                    if st.button("比較リストに追加", key=f"compare_{candidate['id']}"):
                        if 'compare_list' not in st.session_state:
                            st.session_state.compare_list = []
                        if candidate['id'] not in st.session_state.compare_list:
                            st.session_state.compare_list.append(candidate['id'])
                            st.success("比較リストに追加しました")

                st.markdown("---")

        # 比較リスト
        if 'compare_list' in st.session_state and len(st.session_state.compare_list) > 0:
            st.markdown("### 📊 候補者比較")
            if st.button("比較リストをクリア"):
                st.session_state.compare_list = []
                st.rerun()

            compare_candidates = [c for c in st.session_state.candidates if c['id'] in st.session_state.compare_list]

            if len(compare_candidates) > 0:
                # 比較テーブル
                comparison_data = {
                    '名前': [c['name'] for c in compare_candidates],
                    '年齢': [c['age'] for c in compare_candidates],
                    '現職': [c['current_position'] for c in compare_candidates],
                    '適合度': [f"{c['match_score']}%" for c in compare_candidates],
                    '判断特性': [c['decision_style'] for c in compare_candidates],
                    'Experience Cards': [c['experience_cards'] for c in compare_candidates]
                }
                df = pd.DataFrame(comparison_data)
                st.dataframe(df, use_container_width=True)

with tab2:
    st.subheader("プロジェクト管理")

    st.markdown("### 📝 新規プロジェクト登録")

    with st.form("new_project_form"):
        col1, col2 = st.columns(2)

        with col1:
            project_name = st.text_input("プロジェクト名")
            project_type = st.selectbox(
                "プロジェクト種別",
                ["新規事業", "既存事業改善", "組織変革", "システム刷新", "その他"]
            )
            project_phase = st.selectbox(
                "現在のフェーズ",
                ["企画", "立ち上げ", "実行中", "完了"]
            )

        with col2:
            required_role = st.text_input("求める役割")
            budget = st.number_input("予算（万円）", 0, 100000, 0)
            duration = st.number_input("期間（ヶ月）", 1, 60, 12)

        project_context = st.text_area(
            "プロジェクトの文脈・背景",
            placeholder="どのような状況で、何を実現したいのか、なぜこのタイミングなのかを記載してください"
        )

        required_experience = st.text_area(
            "求める経験・判断特性",
            placeholder="候補者にどのような経験や判断力を期待するか具体的に記載してください"
        )

        submit_project = st.form_submit_button("プロジェクトを登録", type="primary")

        if submit_project:
            if project_name and project_context:
                new_project = {
                    'name': project_name,
                    'type': project_type,
                    'phase': project_phase,
                    'role': required_role,
                    'budget': budget,
                    'duration': duration,
                    'context': project_context,
                    'required_experience': required_experience
                }
                st.session_state.projects.append(new_project)
                st.success(f"プロジェクト「{project_name}」を登録しました")
            else:
                st.error("プロジェクト名と文脈は必須です")

    st.markdown("---")

    if len(st.session_state.projects) > 0:
        st.markdown("### 📋 登録済みプロジェクト")
        for i, project in enumerate(st.session_state.projects):
            with st.expander(f"📁 {project['name']} ({project['type']})"):
                col1, col2 = st.columns([3, 1])

                with col1:
                    st.markdown(f"**フェーズ:** {project['phase']}")
                    st.markdown(f"**役割:** {project['role']}")
                    st.markdown(f"**期間:** {project['duration']}ヶ月")
                    st.markdown(f"**予算:** {project['budget']:,}万円")

                    st.markdown("**文脈・背景:**")
                    st.write(project['context'])

                    st.markdown("**求める経験:**")
                    st.write(project['required_experience'])

                with col2:
                    if st.button("候補者検索", key=f"search_project_{i}"):
                        st.info("この条件で候補者を検索します")
                    if st.button("編集", key=f"edit_project_{i}"):
                        st.info("編集機能は今後実装予定です")
                    if st.button("削除", key=f"delete_project_{i}"):
                        st.warning("削除機能は今後実装予定です")
    else:
        st.info("まだプロジェクトが登録されていません")

with tab3:
    st.subheader("分析・レポート")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("総候補者数", "127", "+8")
    with col2:
        st.metric("送信オファー数", "23", "+5")
    with col3:
        st.metric("マッチング成立", "12", "+3")
    with col4:
        st.metric("平均適合度", "84%", "+2%")

    st.markdown("---")

    # グラフエリア
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 📊 経験文脈の分布")

        contexts_count = {
            '新規事業': 45,
            '組織変革': 38,
            'ターンアラウンド': 32,
            'M&A・PMI': 28,
            'グロース': 42,
            'レガシー刷新': 25
        }

        fig = go.Figure(data=[
            go.Bar(x=list(contexts_count.keys()), y=list(contexts_count.values()))
        ])
        fig.update_layout(height=300, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("### 📈 マッチング成立率の推移")

        months = ['8月', '9月', '10月', '11月', '12月', '1月']
        success_rate = [15, 22, 28, 35, 42, 48]

        fig = go.Figure(data=[
            go.Scatter(x=months, y=success_rate, mode='lines+markers', line=dict(color='#1f77b4', width=3))
        ])
        fig.update_layout(height=300, showlegend=False, yaxis_title="成立率 (%)")
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    st.markdown("### 📋 最近のマッチング")

    recent_matches = pd.DataFrame({
        '候補者': ['山田太郎', '佐藤花子', '鈴木一郎', '田中美咲', '高橋誠'],
        'プロジェクト': ['新規DX事業', 'プロダクト刷新', 'システム移行', 'マーケ強化', 'M&A統合'],
        '適合度': ['95%', '88%', '82%', '79%', '91%'],
        'ステータス': ['交渉中', '成立', '検討中', '辞退', '成立'],
        '日付': ['2026-01-10', '2026-01-08', '2026-01-05', '2026-01-03', '2025-12-28']
    })

    st.dataframe(recent_matches, use_container_width=True)

# サイドバー
with st.sidebar:
    st.markdown("### 🎯 検索のコツ")
    st.info("""
    **効果的な検索のために:**
    - スキルではなく「文脈」で検索
    - 複数の経験文脈を組み合わせる
    - 判断特性でフィルタリング
    - プロジェクトの背景を詳細に記載
    """)

    st.markdown("---")

    st.markdown("### 💡 マッチング精度向上のヒント")
    st.markdown("""
    1. プロジェクトの文脈を明確に
    2. 求める判断特性を具体化
    3. 候補者との対話を重視
    """)

    st.markdown("---")

    st.markdown("### 📞 サポート")
    if st.button("カスタマーサポートに連絡"):
        st.success("サポートチームから連絡いたします")
