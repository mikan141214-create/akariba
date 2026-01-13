import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime, timedelta

st.set_page_config(page_title="管理者パネル", page_icon="⚙️", layout="wide")

# 管理者認証（簡易版）
if 'is_admin' not in st.session_state:
    st.session_state.is_admin = False

if not st.session_state.is_admin:
    st.title("🔐 管理者ログイン")

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        username = st.text_input("ユーザー名")
        password = st.text_input("パスワード", type="password")

        if st.button("ログイン", type="primary", use_container_width=True):
            if username == "admin" and password == "admin":
                st.session_state.is_admin = True
                st.rerun()
            else:
                st.error("ユーザー名またはパスワードが正しくありません")

        st.info("デモ用: ユーザー名=admin, パスワード=admin")

else:
    # 管理者パネルのメインコンテンツ
    st.title("⚙️ 管理者パネル")

    # サマリーダッシュボード
    st.markdown("## 📊 システム概要")

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.metric("総ユーザー数", "342", "+12")
    with col2:
        st.metric("インタビュー完了", "187", "+8")
    with col3:
        st.metric("Experience Cards", "523", "+15")
    with col4:
        st.metric("マッチング成立", "94", "+7")
    with col5:
        st.metric("アクティブ企業", "28", "+3")

    st.markdown("---")

    # タブ
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "👥 インタビュアー管理",
        "📝 編集レビュー",
        "📈 品質スコア",
        "🎯 マッチング分析",
        "⚙️ システム設定"
    ])

    with tab1:
        st.subheader("インタビュアー管理")

        # インタビュアー一覧
        interviewers_data = pd.DataFrame({
            'ID': [1, 2, 3, 4, 5],
            '名前': ['佐藤花子', '鈴木一郎', '田中美咲', '高橋誠', '伊藤優子'],
            '認定日': ['2025-06-15', '2025-07-20', '2025-08-10', '2025-09-05', '2025-10-12'],
            'インタビュー数': [45, 38, 52, 29, 41],
            '平均評価': [4.8, 4.6, 4.9, 4.5, 4.7],
            '品質スコア': [92, 88, 95, 85, 90],
            'ステータス': ['アクティブ', 'アクティブ', 'アクティブ', '休止中', 'アクティブ']
        })

        st.dataframe(interviewers_data, use_container_width=True)

        st.markdown("---")

        # 新規インタビュアー登録
        st.markdown("### ➕ 新規インタビュアー登録")

        col1, col2 = st.columns(2)

        with col1:
            new_name = st.text_input("氏名")
            new_email = st.text_input("メールアドレス")
            new_experience = st.number_input("インタビュー経験年数", 0, 30, 0)

        with col2:
            new_specialty = st.multiselect(
                "専門領域",
                ["新規事業", "組織変革", "技術", "マーケティング", "経営戦略", "人事・組織"]
            )
            new_capacity = st.number_input("月間対応可能数", 0, 50, 10)

        new_notes = st.text_area("備考")

        if st.button("登録", type="primary"):
            if new_name and new_email:
                st.success(f"{new_name}さんをインタビュアーとして登録しました")
            else:
                st.error("氏名とメールアドレスは必須です")

        st.markdown("---")

        # インタビュアーパフォーマンス
        st.markdown("### 📊 インタビュアーパフォーマンス")

        perf_col1, perf_col2 = st.columns(2)

        with perf_col1:
            st.markdown("#### インタビュー実施数（月別）")

            months = ['8月', '9月', '10月', '11月', '12月', '1月']
            interviewer_counts = {
                '佐藤花子': [8, 9, 7, 8, 7, 6],
                '鈴木一郎': [6, 7, 6, 7, 6, 6],
                '田中美咲': [9, 10, 8, 9, 8, 8]
            }

            fig = go.Figure()
            for name, counts in interviewer_counts.items():
                fig.add_trace(go.Scatter(
                    x=months,
                    y=counts,
                    mode='lines+markers',
                    name=name
                ))
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)

        with perf_col2:
            st.markdown("#### 平均評価スコア")

            names = list(interviewer_counts.keys())
            scores = [4.8, 4.6, 4.9]

            fig = go.Figure(data=[
                go.Bar(x=names, y=scores, marker_color=['#1f77b4', '#ff7f0e', '#2ca02c'])
            ])
            fig.update_layout(height=300, yaxis_range=[0, 5])
            st.plotly_chart(fig, use_container_width=True)

    with tab2:
        st.subheader("Experience Card 編集レビュー")

        # レビュー待ちカード
        st.markdown("### 🔍 レビュー待ちカード")

        review_filter = st.selectbox(
            "フィルター",
            ["すべて", "新規作成", "更新申請", "品質改善必要"]
        )

        pending_reviews = [
            {
                'id': 1,
                'user': '山田太郎',
                'title': '新規事業立ち上げとゼロイチフェーズの乗り越え',
                'interviewer': '佐藤花子',
                'type': '新規作成',
                'submitted': datetime.now() - timedelta(days=2),
                'status': 'レビュー待ち'
            },
            {
                'id': 2,
                'user': '田中次郎',
                'title': 'グローバル展開における市場開拓',
                'interviewer': '鈴木一郎',
                'type': '更新申請',
                'submitted': datetime.now() - timedelta(days=1),
                'status': 'レビュー待ち'
            },
            {
                'id': 3,
                'user': '佐々木三郎',
                'title': 'デジタルトランスフォーメーションの推進',
                'interviewer': '田中美咲',
                'type': '新規作成',
                'submitted': datetime.now() - timedelta(hours=5),
                'status': 'レビュー待ち'
            }
        ]

        for review in pending_reviews:
            with st.expander(f"📄 {review['title']} - {review['user']}", expanded=False):
                col1, col2 = st.columns([3, 1])

                with col1:
                    st.markdown(f"**ユーザー:** {review['user']}")
                    st.markdown(f"**インタビュアー:** {review['interviewer']}")
                    st.markdown(f"**種別:** {review['type']}")
                    st.markdown(f"**提出日時:** {review['submitted'].strftime('%Y-%m-%d %H:%M')}")

                    st.markdown("**カード内容プレビュー:**")
                    st.info("実際のExperience Cardの内容がここに表示されます")

                    # レビューコメント
                    review_comment = st.text_area(
                        "レビューコメント",
                        key=f"comment_{review['id']}",
                        placeholder="改善点や承認理由を記載してください"
                    )

                with col2:
                    st.markdown("**品質チェック**")

                    clarity = st.slider("明確性", 0, 10, 7, key=f"clarity_{review['id']}")
                    specificity = st.slider("具体性", 0, 10, 8, key=f"spec_{review['id']}")
                    reproducibility = st.slider("再現性", 0, 10, 6, key=f"repro_{review['id']}")

                    total_score = (clarity + specificity + reproducibility) / 3
                    st.metric("総合スコア", f"{total_score:.1f}/10")

                    st.markdown("---")

                    col_a, col_b = st.columns(2)
                    with col_a:
                        if st.button("✅ 承認", key=f"approve_{review['id']}", type="primary"):
                            st.success("承認しました")
                    with col_b:
                        if st.button("🔄 差し戻し", key=f"reject_{review['id']}"):
                            st.warning("差し戻しました")

        st.markdown("---")

        # レビュー統計
        st.markdown("### 📊 レビュー統計")

        stat_col1, stat_col2, stat_col3 = st.columns(3)

        with stat_col1:
            st.metric("今週のレビュー数", "18", "+3")
        with stat_col2:
            st.metric("平均レビュー時間", "42分", "-5分")
        with stat_col3:
            st.metric("承認率", "87%", "+2%")

    with tab3:
        st.subheader("品質スコア管理")

        # 品質基準設定
        st.markdown("### ⚙️ 品質基準設定")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### インタビュー品質基準")
            min_duration = st.slider("最低インタビュー時間（分）", 60, 180, 90)
            min_depth = st.slider("最低深掘り回数", 3, 10, 5)
            required_elements = st.multiselect(
                "必須要素",
                ["判断特性", "再現条件", "文脈", "失敗経験", "学習"],
                default=["判断特性", "再現条件", "文脈"]
            )

        with col2:
            st.markdown("#### 編集品質基準")
            min_clarity = st.slider("最低明確性スコア", 0, 10, 7)
            min_specificity = st.slider("最低具体性スコア", 0, 10, 7)
            min_reproducibility = st.slider("最低再現性スコア", 0, 10, 6)

        if st.button("基準を保存", type="primary"):
            st.success("品質基準を保存しました")

        st.markdown("---")

        # 品質スコア分布
        st.markdown("### 📊 品質スコア分布")

        score_col1, score_col2 = st.columns(2)

        with score_col1:
            st.markdown("#### Experience Card品質分布")

            score_ranges = ['0-50', '51-60', '61-70', '71-80', '81-90', '91-100']
            card_counts = [5, 12, 45, 128, 245, 88]

            fig = go.Figure(data=[
                go.Bar(x=score_ranges, y=card_counts, marker_color='#1f77b4')
            ])
            fig.update_layout(height=300, xaxis_title="スコア範囲", yaxis_title="カード数")
            st.plotly_chart(fig, use_container_width=True)

        with score_col2:
            st.markdown("#### インタビュアー別平均スコア")

            interviewers = ['佐藤花子', '鈴木一郎', '田中美咲', '高橋誠', '伊藤優子']
            avg_scores = [92, 88, 95, 85, 90]

            fig = go.Figure(data=[
                go.Bar(x=interviewers, y=avg_scores, marker_color='#2ca02c')
            ])
            fig.update_layout(height=300, yaxis_range=[0, 100], yaxis_title="平均スコア")
            st.plotly_chart(fig, use_container_width=True)

        st.markdown("---")

        # 低品質アラート
        st.markdown("### ⚠️ 品質改善が必要なカード")

        low_quality_cards = pd.DataFrame({
            'ユーザー': ['佐々木三郎', '山本五郎', '木村七子'],
            'カードタイトル': ['事業計画の策定', 'チームビルディング', 'マーケット調査'],
            '品質スコア': [45, 52, 58],
            '問題点': ['具体性不足', '再現性不明確', '文脈が曖昧'],
            'インタビュアー': ['高橋誠', '伊藤優子', '佐藤花子']
        })

        st.dataframe(low_quality_cards, use_container_width=True)

    with tab4:
        st.subheader("マッチング精度分析")

        # 全体指標
        st.markdown("### 📊 マッチング全体指標")

        metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)

        with metric_col1:
            st.metric("総マッチング数", "387", "+23")
        with metric_col2:
            st.metric("成立率", "24.3%", "+1.2%")
        with metric_col3:
            st.metric("平均適合度", "84.2%", "+0.8%")
        with metric_col4:
            st.metric("満足度", "4.6/5.0", "+0.2")

        st.markdown("---")

        # マッチング推移
        st.markdown("### 📈 マッチング成立数の推移")

        months = ['8月', '9月', '10月', '11月', '12月', '1月']
        total_matches = [52, 68, 79, 85, 94, 112]
        successful_matches = [12, 15, 18, 20, 23, 27]

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=months,
            y=total_matches,
            mode='lines+markers',
            name='総マッチング数',
            line=dict(color='#1f77b4', width=3)
        ))
        fig.add_trace(go.Scatter(
            x=months,
            y=successful_matches,
            mode='lines+markers',
            name='成立数',
            line=dict(color='#2ca02c', width=3)
        ))
        fig.update_layout(height=350)
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("---")

        # 文脈別マッチング分析
        st.markdown("### 🎯 文脈別マッチング成功率")

        context_col1, context_col2 = st.columns(2)

        with context_col1:
            contexts = ['新規事業', '組織変革', 'ターンアラウンド', 'M&A・PMI', 'グロース']
            success_rates = [32, 28, 25, 22, 35]

            fig = go.Figure(data=[
                go.Bar(x=contexts, y=success_rates, marker_color='#ff7f0e')
            ])
            fig.update_layout(height=300, yaxis_title="成功率 (%)", yaxis_range=[0, 40])
            st.plotly_chart(fig, use_container_width=True)

        with context_col2:
            st.markdown("#### 改善提案")
            st.markdown("""
            **高成功率の文脈:**
            - グロースフェーズ (35%)
            - 新規事業 (32%)

            **改善が必要な文脈:**
            - M&A・PMI (22%) → 候補者プールの拡充
            - ターンアラウンド (25%) → 検索アルゴリズムの調整

            **推奨アクション:**
            1. M&A経験者のインタビュー強化
            2. ターンアラウンド文脈の定義見直し
            """)

        st.markdown("---")

        # 適合度と成立率の関係
        st.markdown("### 📊 適合度スコアと成立率の関係")

        score_ranges = ['60-70', '70-80', '80-90', '90-100']
        conversion_rates = [8, 15, 28, 45]

        fig = go.Figure(data=[
            go.Scatter(
                x=score_ranges,
                y=conversion_rates,
                mode='lines+markers',
                marker=dict(size=12),
                line=dict(color='#d62728', width=3)
            )
        ])
        fig.update_layout(height=300, xaxis_title="適合度スコア", yaxis_title="成立率 (%)")
        st.plotly_chart(fig, use_container_width=True)

        st.info("適合度90%以上のマッチングは成立率が45%と非常に高い傾向にあります")

    with tab5:
        st.subheader("システム設定")

        settings_tab1, settings_tab2, settings_tab3 = st.tabs([
            "一般設定",
            "通知設定",
            "データ管理"
        ])

        with settings_tab1:
            st.markdown("### ⚙️ 一般設定")

            col1, col2 = st.columns(2)

            with col1:
                st.text_input("システム名", value="Experience Ledger")
                st.text_input("管理者メール", value="admin@example.com")
                st.number_input("セッションタイムアウト（分）", 15, 120, 60)

            with col2:
                st.selectbox("デフォルト言語", ["日本語", "英語"])
                st.selectbox("タイムゾーン", ["Asia/Tokyo", "UTC"])
                maintenance_mode = st.checkbox("メンテナンスモード")

            if st.button("設定を保存", type="primary"):
                st.success("設定を保存しました")

        with settings_tab2:
            st.markdown("### 🔔 通知設定")

            st.checkbox("新規ユーザー登録時", value=True)
            st.checkbox("インタビュー完了時", value=True)
            st.checkbox("Experience Card作成時", value=True)
            st.checkbox("マッチング成立時", value=True)
            st.checkbox("品質スコア低下時", value=True)

            if st.button("通知設定を保存", type="primary"):
                st.success("通知設定を保存しました")

        with settings_tab3:
            st.markdown("### 💾 データ管理")

            st.markdown("#### データエクスポート")

            export_type = st.selectbox(
                "エクスポート対象",
                ["すべてのデータ", "ユーザーデータ", "Experience Cards", "マッチングデータ"]
            )

            export_format = st.selectbox("形式", ["CSV", "JSON", "Excel"])

            if st.button("エクスポート実行"):
                st.success(f"{export_type}を{export_format}形式でエクスポートしました")

            st.markdown("---")

            st.markdown("#### データバックアップ")

            last_backup = "2026-01-12 03:00:00"
            st.info(f"最終バックアップ: {last_backup}")

            if st.button("今すぐバックアップ"):
                st.success("バックアップを開始しました")

            st.markdown("---")

            st.markdown("#### ⚠️ 危険な操作")

            st.warning("以下の操作は元に戻せません。慎重に実行してください。")

            if st.button("すべてのセッションをクリア", type="secondary"):
                st.error("すべてのユーザーがログアウトされました")

    # サイドバー
    with st.sidebar:
        st.markdown(f"### 👤 ログイン中: 管理者")

        if st.button("ログアウト"):
            st.session_state.is_admin = False
            st.rerun()

        st.markdown("---")

        st.markdown("### 📊 今日の統計")
        st.metric("新規ユーザー", "5")
        st.metric("完了インタビュー", "3")
        st.metric("新規カード", "7")
        st.metric("マッチング成立", "2")

        st.markdown("---")

        st.markdown("### ⚠️ アラート")
        st.warning("レビュー待ちカード: 8件")
        st.info("システムアップデート利用可能")

        st.markdown("---")

        st.markdown("### 🔗 クイックリンク")
        st.markdown("""
        - [システムログ](#)
        - [ユーザーサポート](#)
        - [API ドキュメント](#)
        - [ヘルプセンター](#)
        """)
