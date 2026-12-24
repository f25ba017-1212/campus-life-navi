"""
行事に関するエンドポイント
"""
from flask import Blueprint, current_app, jsonify, request
from services.event_service import EventService

event_bp = Blueprint('event', __name__)
event_service = EventService()

@event_bp.route('/events', methods=['GET'])
def get_events():
    """行事一覧を取得（フィルター対応）"""
    try:
        # クエリパラメータを取得
        month = request.args.get('month')
        area = request.args.get('area')

        # 月のバリデーション（1〜12の範囲チェック）
        if month is not None:
            try:
                month_int = int(month)
                if month_int < 1 or month_int > 12:
                    return jsonify({'error': '月は1〜12の範囲で指定してください'}), 400
            except ValueError:
                return jsonify({'error': '月は1〜12の数値で指定してください'}), 400

        # フィルター適用
        if month and area:
            events = event_service.get_events_by_month_and_area(month, area)
        elif month:
            events = event_service.get_events_by_month(month)
        elif area:
            events = event_service.get_events_by_area(area)
        else:
            events = event_service.get_all_events()

        return jsonify(events)
    except Exception:
        # 詳細はサーバーログだけに記録し、利用者には決まったメッセージを返す
        current_app.logger.exception('行事取得エラー')
        return jsonify({'error': '行事の取得に失敗しました'}), 500

@event_bp.route('/events/search', methods=['GET'])
def search_events():
    """行事を検索"""
    try:
        keyword = request.args.get('q', '')
        if not keyword:
            return jsonify({'error': 'キーワードが指定されていません'}), 400

        events = event_service.search_events(keyword)
        return jsonify(events)
    except Exception:
        # 詳細はサーバーログだけに記録し、利用者には決まったメッセージを返す
        current_app.logger.exception('行事検索エラー')
        return jsonify({'error': '行事の検索に失敗しました'}), 500
