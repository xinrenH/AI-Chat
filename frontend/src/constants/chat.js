export const CHAT_STATE = {
  INIT: 'init',
  INTENT_DETECTED: 'intent_detected',
  AGENT_ROUNDS: 'agent_rounds',
  SUMMARY_SHOWN: 'summary_shown',
}

export const ROLE = {
  USER: 'user',
  ASSISTANT: 'assistant',
}

export const QUICK_PROMPTS = [
  {
    id: 'app',
    label: '我有一个 App 想法',
    message: '我想做一个能根据宋词自动生成唯美视频的网站',
  },
  {
    id: 'video',
    label: '我有一个视频创意',
    message: '我想做一个AI短视频，古风美女在雨中弹古筝',
  },
]

export const WELCOME_MESSAGE =
  '你好，我是「灵感织机」导航员。请告诉我，你的想法是什么？'
