"""Configuration form translations."""

DATA = {
    "plugin.field1": {
        "zh": {
            "title": "示例字段",
            "description": "兼容用的占位字段，不参与消息替换；仅用于测试。",
        },
        "en": {
            "title": "Sample field",
            "description": "Compatibility placeholder that does not affect message "
            "replacement. Test use only.",
        },
        "ja": {
            "title": "サンプル項目",
            "description": "互換用のダミー項目で、メッセージ置換には使われません。テスト専用です。",
        },
    },
    "instance.field1": {
        "zh": {
            "title": "示例字段",
            "description": "兼容用的占位字段，不参与消息替换；仅用于测试。",
        },
        "en": {
            "title": "Sample field",
            "description": "Compatibility placeholder that does not affect message "
            "replacement. Test use only.",
        },
        "ja": {
            "title": "サンプル項目",
            "description": "互換用のダミー項目で、メッセージ置換には使われません。テスト専用です。",
        },
    },
}


def extra(path: str) -> dict:
    return {"x-i18n": DATA[path]}
