import streamlit as st
import pandas as pd

# --- 1. 页面配置 ---
st.set_page_config(page_title="极客素养排课系统", layout="wide", initial_sidebar_state="expanded")

# --- 2. 注入终极版 CSS 样式 ---
st.markdown("""
    <style>
    /* 科技感网格背景 */
    .stApp { background-color: #F4F7FB; background-image: radial-gradient(#D8E2EB 1px, transparent 1px); background-size: 24px 24px; }
    /* 侧边栏样式优化 */
    [data-testid="stSidebar"] { background-color: #FFFFFF; border-right: 1px solid #E0E6ED; box-shadow: 2px 0 10px rgba(0,0,0,0.02); }
    /* 修复侧边栏按钮，保持透明 */
    [data-testid="stHeader"] { background-color: transparent; }
    /* 缩小主页面顶部留白 */
    .block-container { padding-top: 1rem !important; padding-bottom: 2rem !important; }

    /* ==========================================
       🚨 终极去红区 & 组件强制蓝化
       ========================================== */
    button[kind="primary"] { background-color: #0052D4 !important; border-color: #0052D4 !important; color: white !important; }
    button[kind="primary"]:hover { background-color: #003E9F !important; border-color: #003E9F !important; }
    button[kind="secondary"]:hover, button[kind="secondary"]:focus, button[kind="secondary"]:active { border-color: #0052D4 !important; color: #0052D4 !important; box-shadow: none !important; }
    *:focus { outline: none !important; border-color: #0052D4 !important; box-shadow: 0 0 0 1px #0052D4 !important; }
    
    /* 多选框标签去红 */
    span[data-baseweb="tag"] { background-color: #E8F0FE !important; color: #0052D4 !important; border: 1px solid #C4D7F5 !important; border-radius: 4px !important; }
    span[data-baseweb="tag"] span { background-color: transparent !important; }
    span[data-baseweb="tag"] svg { fill: #0052D4 !important; }
    /* 单选框去红 */
    div[data-baseweb="radio"] input:checked + div { background-color: #0052D4 !important; border-color: #0052D4 !important; }
    div[data-baseweb="radio"] div:first-child { border-color: #0052D4 !important; }
    
    /* Tabs 标签页底部的红线改为极客蓝 */
    div[data-baseweb="tab-highlight"] { background-color: #0052D4 !important; height: 3px; }
    div[data-baseweb="tab-list"] button { font-size: 1.1em; font-weight: bold; }
    div[data-baseweb="tab-list"] button[aria-selected="true"] { color: #0052D4 !important; }
    /* ========================================== */

    /* 卡片设计升级 */
    .course-card {
        background: #FFFFFF; padding: 20px; border-radius: 12px; border-left: 5px solid #0052D4;
        box-shadow: 0 4px 15px rgba(0, 82, 212, 0.05); margin-bottom: 16px; transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
        position: relative; overflow: hidden; border: 1px solid #EAF0F6;
    }
    .course-card::after { content: ''; position: absolute; top: -30px; right: -30px; width: 80px; height: 80px; background: linear-gradient(135deg, rgba(0, 198, 255, 0.15), rgba(0, 82, 212, 0.05)); border-radius: 50%; }
    .course-card:hover { transform: translateY(-5px); box-shadow: 0 8px 25px rgba(0, 82, 212, 0.12); border: 1px solid #C4D7F5; }
    .time-text { color: #0052D4; font-size: 1.2em; font-weight: 700; margin-bottom: 8px; display: block; letter-spacing: 0.5px;}
    .info-text { color: #333333; font-size: 1em; line-height: 1.8; font-weight: 500;}
    .teacher-text { color: #666666; font-size: 0.9em; margin-top: 6px; display: flex; align-items: center; gap: 5px;}
    .class-badge { background: linear-gradient(90deg, #E8F0FE, #F4F7FB); color: #0052D4; padding: 5px 12px; border-radius: 20px; font-size: 0.85em; font-weight: 600; display: inline-block; margin-top: 12px; border: 1px solid #D2E3FC; }
    .conflict-alert { padding: 12px 16px; background-color: #FFF3E0; border-left: 4px solid #FF9800; color: #E65100; border-radius: 4px; font-weight: bold; margin-bottom: 10px; line-height: 1.5; }
    </style>
    """, unsafe_allow_html=True)

# --- 3. 极客素养 品牌置顶 Header ---
st.markdown("""
    <div style='text-align: center; margin-top: -30px; margin-bottom: 25px;'>
        <h1 style='color: #0052D4; letter-spacing: 12px; font-size: 3.2em; margin: 0; font-weight: 800;'>极客素养</h1>
        <div style='color: #8898AA; letter-spacing: 4px; font-size: 1em; margin-top: 5px; font-weight: 500;'>中 心 教 务 排 课 工 作 台</div>
    </div>
""", unsafe_allow_html=True)

# --- 4. 状态初始化 (新增教室库) ---
if 'db_campuses' not in st.session_state:
    st.session_state.db_campuses = pd.DataFrame({"校区名称": ["南海校区", "桂城校区", "灯湖校区"]})
if 'db_teachers' not in st.session_state:
    st.session_state.db_teachers = pd.DataFrame({"教师姓名": ["唐唐老师", "Maxwell", "新老师A", "新老师B"]})
if 'db_times' not in st.session_state:
    st.session_state.db_times = pd.DataFrame({"上课时段 (HH:MM-HH:MM)": ["08:30-10:30", "10:40-12:40", "14:00-16:00", "16:10-18:10"]})
if 'db_classrooms' not in st.session_state:
    st.session_state.db_classrooms = pd.DataFrame({"教室门牌": ["101室", "102室", "203室", "305室", "思维实验室"]})

if 'schedule_data' not in st.session_state:
    st.session_state.schedule_data = pd.DataFrame(columns=["周几", "时段", "老师", "班级", "校区", "教室"])

# 提取当前可用的列表
campuses_list = st.session_state.db_campuses['校区名称'].tolist()
teachers_list = st.session_state.db_teachers['教师姓名'].tolist()
times_list = st.session_state.db_times['上课时段 (HH:MM-HH:MM)'].tolist()
classrooms_list = st.session_state.db_classrooms['教室门牌'].tolist()

# --- 核心算法：高级时间交叉碰撞检测 ---
def check_time_conflict(time_str1, time_str2):
    try:
        def to_minutes(t_str):
            h, m = map(int, t_str.strip().split(':'))
            return h * 60 + m
        s1, e1 = map(to_minutes, time_str1.split('-'))
        s2, e2 = map(to_minutes, time_str2.split('-'))
        return max(s1, s2) < min(e1, e2)
    except Exception:
        return time_str1 == time_str2

# --- 5. 双引擎架构：标签页切换 ---
tab_dashboard, tab_settings = st.tabs(["📊 排课工作台", "⚙️ 基础数据管理"])

# ==========================================
# 选项卡 1：排课工作台 (主界面)
# ==========================================
with tab_dashboard:
    with st.sidebar:
        st.markdown("<h3 style='color:#0052D4; margin-bottom:0; text-align: center;'>➕ 新增排课</h3>", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        
        if not teachers_list or not campuses_list or not times_list or not classrooms_list:
            st.warning("⚠️ 请先在【基础数据管理】中完善基础信息。")
        else:
            new_teacher = st.selectbox("👤 授课教师", teachers_list)
            new_day = st.selectbox("📅 上课日期", ["周一", "周二", "周三", "周四", "周五", "周六", "周日"], index=5)
            new_time = st.selectbox("⏱️ 上课时段", times_list)
            new_campus = st.selectbox("🏫 所在校区", campuses_list)
            new_classroom = st.selectbox("🚪 教室门牌", classrooms_list) # 改为下拉选择
            new_classname = st.text_input("🚀 班级名称", "思维训练营")
            
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("生成课表", type="primary", use_container_width=True):
                conflict_found = False
                error_message = ""
                df_current = st.session_state.schedule_data
                
                # 🚨 检测 1：教师时间冲突检测
                teacher_day_courses = df_current[(df_current['老师'] == new_teacher) & (df_current['周几'] == new_day)]
                for _, row in teacher_day_courses.iterrows():
                    if check_time_conflict(row['时段'], new_time):
                        conflict_found = True
                        error_message = f"👨‍🏫 教师分身乏术！<br>【{new_teacher}】 在 {row['时段']} 已经安排了【{row['班级']}】"
                        break
                
                # 🚨 检测 2：教室空间冲突检测 (如果老师没冲突，再查教室)
                if not conflict_found:
                    room_day_courses = df_current[(df_current['教室'] == new_classroom) & (df_current['校区'] == new_campus) & (df_current['周几'] == new_day)]
                    for _, row in room_day_courses.iterrows():
                        if check_time_conflict(row['时段'], new_time):
                            conflict_found = True
                            error_message = f"🚪 教室已被占用！<br>【{new_campus} - {new_classroom}】 在 {row['时段']} 正由【{row['老师']}】上课"
                            break
                
                if conflict_found:
                    st.markdown(f'<div class="conflict-alert">⚠️ <b>排课失败</b><br>{error_message}</div>', unsafe_allow_html=True)
                else:
                    new_row = {"周几": new_day, "时段": new_time, "老师": new_teacher, "班级": new_classname, "校区": new_campus, "教室": new_classroom}
                    st.session_state.schedule_data = pd.concat([df_current, pd.DataFrame([new_row])], ignore_index=True)
                    st.info("✅ 课程已成功加入课表！")

    df = st.session_state.schedule_data

    # 顶部数据看板
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("总排课数 (节)", len(df))
    col2.metric("覆盖校区 (个)", df['校区'].nunique())
    col3.metric("授课教师 (人)", df['老师'].nunique())
    col4.metric("使用教室 (间)", df['教室'].nunique())
    st.markdown("<br>", unsafe_allow_html=True)

    # 全局筛选区域
    with st.container():
        st.markdown("<span style='color:#0052D4; font-weight:bold;'>🔍 快速检索</span>", unsafe_allow_html=True)
        sc1, sc2, sc3 = st.columns([2, 2, 1])
        with sc1:
            filter_campus = st.multiselect("📌 选择校区", campuses_list, default=campuses_list)
        with sc2:
            filter_teacher = st.multiselect("👤 选择老师", teachers_list, default=teachers_list)
        with sc3:
            view_type = st.radio("👁️ 视图模式", ["图形卡片", "原始表格"])

    st.markdown("<hr style='border: 1px dashed #D2E3FC; margin-bottom: 25px;'>", unsafe_allow_html=True)

    filtered_df = df[df['校区'].isin(filter_campus) & df['老师'].isin(filter_teacher)]

    if view_type == "图形卡片":
        active_days = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]
        present_days = [day for day in active_days if day in filtered_df['周几'].values]
        
        if not present_days:
            st.info("✨ 当前筛选条件下暂无排课数据")
        else:
            cols = st.columns(len(present_days))
            for i, day in enumerate(present_days):
                with cols[i]:
                    st.markdown(f"<h3 style='border-left: 4px solid #0052D4; padding-left: 10px;'>📅 {day}</h3>", unsafe_allow_html=True)
                    day_df = filtered_df[filtered_df['周几'] == day].sort_values("时段")
                    
                    for _, row in day_df.iterrows():
                        st.markdown(f"""
                            <div class="course-card">
                                <span class="time-text">⏱ {row['时段']}</span>
                                <div class="info-text">🏫 {row['校区']} · 🚪 {row['教室']}</div>
                                <div class="teacher-text">👨‍🏫 授课：{row['老师']}</div>
                                <div class="class-badge">🚀 {row['班级']}</div>
                            </div>
                        """, unsafe_allow_html=True)
    else:
        st.dataframe(filtered_df, use_container_width=True, hide_index=True)

    st.markdown("<br><br>", unsafe_allow_html=True)
    if not filtered_df.empty:
        st.download_button(
            label="📥 下载当前课表 (Excel格式)",
            data=filtered_df.to_csv(index=False).encode('utf_8_sig'),
            file_name='Geek_Schedule.csv',
            mime='text/csv',
            type="primary"
        )

# ==========================================
# 选项卡 2：基础数据管理 (CRUD 后台)
# ==========================================
with tab_settings:
    st.markdown("### ⚙️ 极客素养动态数据库")
    st.markdown("💡 *提示：您可以直接在表格中点击单元格修改，或者滚动到底部点击 **(+) 添加行**。选中行按 Delete 键可删除。数据会自动同步到排课系统。*")
    st.markdown("<br>", unsafe_allow_html=True)

    # 布局改为 2行 x 2列，更宽敞
    row1_col1, row1_col2 = st.columns(2)
    with row1_col1:
        st.markdown("<span style='color:#0052D4; font-weight:bold;'>👨‍🏫 教师名册管理</span>", unsafe_allow_html=True)
        st.session_state.db_teachers = st.data_editor(st.session_state.db_teachers, num_rows="dynamic", use_container_width=True, key="edit_teachers", height=200)
    with row1_col2:
        st.markdown("<span style='color:#0052D4; font-weight:bold;'>🏢 校区点位管理</span>", unsafe_allow_html=True)
        st.session_state.db_campuses = st.data_editor(st.session_state.db_campuses, num_rows="dynamic", use_container_width=True, key="edit_campuses", height=200)

    st.markdown("<br>", unsafe_allow_html=True)
    
    row2_col1, row2_col2 = st.columns(2)
    with row2_col1:
        st.markdown("<span style='color:#0052D4; font-weight:bold;'>⏱️ 上课时段管理 (格式须为 HH:MM-HH:MM)</span>", unsafe_allow_html=True)
        st.session_state.db_times = st.data_editor(st.session_state.db_times, num_rows="dynamic", use_container_width=True, key="edit_times", height=250)
    with row2_col2:
        st.markdown("<span style='color:#0052D4; font-weight:bold;'>🚪 教室门牌管理</span>", unsafe_allow_html=True)
        st.session_state.db_classrooms = st.data_editor(st.session_state.db_classrooms, num_rows="dynamic", use_container_width=True, key="edit_classrooms", height=250)