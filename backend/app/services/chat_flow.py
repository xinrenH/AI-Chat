from app.services.storage import Message, Session

WELCOME = "你好，我是「灵感织机」导航员。请告诉我，你的想法是什么？"


def detect_intent(text: str) -> str:
    # 中文关键词匹配无需 lower，避免在部分环境下编码异常影响匹配结果
    if any(k in text for k in ["App", "APP", "app", "网站", "工具", "平台", "产品"]):
        return "product"
    if any(k in text for k in ["视频", "短片", "动画", "画面", "视觉", "AI视频", "ai视频"]):
        return "visual"
    if any(k in text for k in ["小说", "故事", "剧本", "写作"]):
        return "unsupported"
    return "unknown"


def handle_message(session: Session, text: str) -> tuple[str, str | None]:
    if session.state == "init":
        intent = detect_intent(text)
        session.intent_type = intent
        session.state = "agent_rounds"
        session.round_count = 1

        if intent == "product":
            session.sub_agent = "product_manager"
            reply = "已识别为产品方向，我将切换到产品经理模式。你设想的主要用户是谁？"
            return reply, None
        if intent == "visual":
            session.sub_agent = "art_director"
            reply = "已识别为视觉创意方向，我将切换到创意总监模式。你想传达什么情绪？"
            return reply, None
        if intent == "unsupported":
            session.state = "init"
            session.sub_agent = None
            reply = "当前MVP暂不支持小说/故事方向。你可以先试试产品工具或视频视觉方向。"
            return reply, None

        session.state = "init"
        session.sub_agent = None
        reply = "我还不能准确判断方向。请补充：你是偏产品工具，还是偏视频视觉创作？"
        return reply, None

    if session.state == "agent_rounds":
        session.round_count += 1
        if session.round_count <= 3:
            if session.sub_agent == "product_manager":
                return "继续聚焦产品：这个工具最核心的使用场景是什么？", None
            return "继续聚焦视觉：请描述一个你最想保留的关键镜头。", None

        session.state = "summary_shown"
        session.summary_markdown = build_summary(session, text)
        return "我已生成方案草稿。你可以继续补充，或导出 Markdown。", session.summary_markdown

    return "方案已生成。你可以继续补充细节，或重置后开始新会话。", session.summary_markdown


def build_summary(session: Session, latest_text: str) -> str:
    if session.intent_type == "product":
        return (
            "# 产品方案草稿\n\n"
            "- 方向：产品/工具\n"
            "- 目标：将模糊创意转为可执行方案\n"
            f"- 最新补充：{latest_text}\n"
            "- 下一步：明确目标用户、核心场景、最小功能集\n"
            "- 推荐工具：VS Code、Figma、项目管理看板\n"
        )
    return (
        "# 视觉创意方案草稿\n\n"
        "- 方向：视频/视觉创作\n"
        "- 目标：将灵感拆解为可落地镜头方案\n"
        f"- 最新补充：{latest_text}\n"
        "- 下一步：补充情绪基调、关键画面、节奏结构\n"
        "- 推荐工具：即梦AI、剪映、分镜脚本模板\n"
    )


def bootstrap_welcome(session: Session) -> None:
    if not session.messages:
        session.messages.append(Message(role="assistant", content=WELCOME))
