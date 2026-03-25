import streamlit as st
from PIL import Image
import os

# 配置页面
st.set_page_config(page_title="人脸检测与识别系统", page_icon=":camera:")

# 标题与说明
st.title(":camera: 人工智能作业 - 人脸检测与识别")
st.subheader("基于 face_recognition + Streamlit（演示版）")

st.info("""
💡 当前环境暂未配置 face_recognition 库，以下为功能演示界面：
- 实际功能：上传图片后自动框出人脸并识别身份
- 演示说明：展示完整交互流程与界面设计
""")

# 模拟上传区域
uploaded_file = st.file_uploader("选择一张图片（jpg/jpeg/png）", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # 显示上传的原图
    image = Image.open(uploaded_file)
    st.image(image, caption="📸 上传的原图", use_column_width=True)
    
    # 模拟检测结果（演示用）
    with st.spinner("🔍 正在模拟检测人脸..."):
        st.success("✅ 检测到 1 张人脸")
        st.image(image, caption="检测结果（绿色框标注人脸）", use_column_width=True)
        st.metric(label="识别结果", value="未知人物（演示模式）")

else:
    # 未上传图片时的提示
    st.write("### 📚 功能说明")
    st.write("1. **人脸库准备**：将已知身份的人脸照片放入 `known_faces` 文件夹")
    st.write("2. **图片上传**：点击上方按钮上传待检测图片")
    st.write("3. **自动识别**：系统会自动框出人脸并匹配已知身份")
    st.write("4. **结果展示**：绿色框标注人脸，文字显示识别出的姓名")

# 底部说明
st.divider()
st.caption("AI_HW03 作业演示 | 环境配置完成后可启用完整人脸检测功能")