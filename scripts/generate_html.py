"""
アクティビスト・アナリスト追跡ダッシュボードHTML生成（詳細表示版）
"""
import json
from datetime import datetime
from pathlib import Path


class DashboardGenerator:
    """HTMLダッシュボードを生成"""
    
    def __init__(self):
        self.template = self.load_template()
        self.stock_master = self.load_stock_master()
    
    def load_stock_master(self):
        """銘柄マスタを読み込み"""
        try:
            with open('data/stock_master.json', 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('stocks', {})
        except FileNotFoundError:
            print("Warning: stock_master.json not found")
            return {}
    
    def get_stock_name(self, code):
        """銘柄コードから会社名を取得"""
        if code in self.stock_master:
            return self.stock_master[code]['name']
        return f"銘柄{code}"
    
    def load_template(self):
        """HTMLテンプレート"""
        return '''<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>アクティビスト・アナリスト追跡</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif;
            background: #f5f7fa;
            color: #2c3e50;
            line-height: 1.6;
        }}
        
        .container {{
            max-width: 1400px;
            margin: 0 auto;
            padding: 20px;
        }}
        
        header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            border-radius: 10px;
            margin-bottom: 30px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }}
        
        header h1 {{
            font-size: 2em;
            margin-bottom: 10px;
        }}
        
        .update-time {{
            opacity: 0.9;
            font-size: 0.9em;
        }}
        
        .stats {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        
        .stat-card {{
            background: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        
        .stat-card h3 {{
            color: #7c3aed;
            font-size: 0.9em;
            margin-bottom: 10px;
            text-transform: uppercase;
        }}
        
        .stat-card .number {{
            font-size: 2.5em;
            font-weight: bold;
            color: #2c3e50;
        }}
        
        .section {{
            background: white;
            padding: 25px;
            border-radius: 10px;
            margin-bottom: 25px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        }}
        
        .section h2 {{
            color: #667eea;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 2px solid #e5e7eb;
        }}
        
        /* アコーディオンスタイル */
        .accordion-item {{
            border-bottom: 1px solid #e5e7eb;
            transition: background 0.2s;
        }}
        
        .accordion-item:hover {{
            background: #f8fafc;
        }}
        
        .accordion-header {{
            padding: 16px 12px;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: space-between;
            user-select: none;
        }}
        
        .accordion-header:active {{
            background: #f1f5f9;
        }}
        
        .accordion-main {{
            display: flex;
            align-items: center;
            gap: 12px;
            flex: 1;
        }}
        
        .accordion-toggle {{
            font-size: 1.2em;
            color: #667eea;
            transition: transform 0.3s;
            width: 20px;
            text-align: center;
        }}
        
        .accordion-item.active .accordion-toggle {{
            transform: rotate(90deg);
        }}
        
        .accordion-content {{
            max-height: 0;
            overflow: hidden;
            transition: max-height 0.3s ease;
            background: #fafbfc;
        }}
        
        .accordion-item.active .accordion-content {{
            max-height: 800px;
        }}
        
        .accordion-inner {{
            padding: 20px;
            border-top: 1px solid #e5e7eb;
        }}
        
        .stock-info {{
            display: flex;
            align-items: center;
            gap: 12px;
        }}
        
        .code {{
            font-family: monospace;
            background: #f1f5f9;
            padding: 4px 8px;
            border-radius: 4px;
            font-weight: 600;
            font-size: 0.9em;
        }}
        
        .stock-name {{
            font-weight: 600;
            color: #1e293b;
        }}
        
        .summary {{
            color: #64748b;
            font-size: 0.95em;
        }}
        
        .badge {{
            display: inline-block;
            padding: 4px 12px;
            border-radius: 12px;
            font-size: 0.85em;
            font-weight: 500;
        }}
        
        .badge-new {{
            background: #dbeafe;
            color: #1e40af;
        }}
        
        .badge-change {{
            background: #fef3c7;
            color: #92400e;
        }}
        
        .badge-buy {{
            background: #dcfce7;
            color: #166534;
        }}
        
        .badge-sell {{
            background: #fee2e2;
            color: #991b1b;
        }}
        
        .badge-neutral {{
            background: #f3f4f6;
            color: #374151;
        }}
        
        .badge-upgrade {{
            background: #dbeafe;
            color: #1e40af;
        }}
        
        .badge-downgrade {{
            background: #fee2e2;
            color: #991b1b;
        }}
        
        .change-positive {{
            color: #16a34a;
            font-weight: 600;
        }}
        
        .change-negative {{
            color: #dc2626;
            font-weight: 600;
        }}
        
        .detail-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 15px;
            margin-bottom: 15px;
        }}
        
        .detail-item {{
            background: white;
            padding: 12px;
            border-radius: 6px;
            border: 1px solid #e5e7eb;
        }}
        
        .detail-label {{
            font-size: 0.85em;
            color: #64748b;
            margin-bottom: 4px;
        }}
        
        .detail-value {{
            font-size: 1.1em;
            font-weight: 600;
            color: #1e293b;
        }}
        
        .key-points {{
            background: #f8fafc;
            padding: 15px;
            border-radius: 6px;
            border-left: 3px solid #667eea;
        }}
        
        .key-points h4 {{
            font-size: 0.9em;
            color: #475569;
            margin-bottom: 10px;
        }}
        
        .key-points ul {{
            list-style: none;
            padding-left: 0;
        }}
        
        .key-points li {{
            padding: 6px 0;
            padding-left: 20px;
            position: relative;
        }}
        
        .key-points li:before {{
            content: "▸";
            position: absolute;
            left: 0;
            color: #667eea;
        }}
        
        .empty-state {{
            text-align: center;
            padding: 40px;
            color: #94a3b8;
        }}
        
        footer {{
            text-align: center;
            padding: 20px;
            color: #64748b;
            font-size: 0.9em;
        }}
        
        @media (max-width: 768px) {{
            .stats {{
                grid-template-columns: 1fr;
            }}
            
            .detail-grid {{
                grid-template-columns: 1fr;
            }}
            
            .accordion-header {{
                padding: 12px 8px;
            }}
            
            .stock-info {{
                flex-direction: column;
                align-items: flex-start;
                gap: 4px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>📊 アクティビスト・アナリスト追跡</h1>
            <p class="update-time">最終更新: {updated_at}</p>
        </header>
        
        <div class="stats">
            <div class="stat-card">
                <h3>大量保有報告</h3>
                <div class="number">{activist_count}</div>
            </div>
            <div class="stat-card">
                <h3>レーティング変更</h3>
                <div class="number">{rating_count}</div>
            </div>
            <div class="stat-card">
                <h3>監視銘柄</h3>
                <div class="number">{watched_stocks}</div>
            </div>
        </div>
        
        <div class="section">
            <h2>🎯 最新アクティビスト動向（大量保有報告）</h2>
            {activist_accordion}
        </div>
        
        <div class="section">
            <h2>📈 アナリストレーティング</h2>
            {rating_accordion}
        </div>
        
        <footer>
            データソース: EDINET（金融庁）、公開アナリストレポート<br>
            自動更新: 毎営業日 7:00 AM<br>
            クリックで詳細を表示
        </footer>
    </div>
    
    <script>
        // アコーディオン機能
        document.querySelectorAll('.accordion-header').forEach(header => {{
            header.addEventListener('click', function() {{
                const item = this.parentElement;
                const wasActive = item.classList.contains('active');
                
                // すべて閉じる（オプション：複数開けるなら削除）
                // document.querySelectorAll('.accordion-item').forEach(i => i.classList.remove('active'));
                
                // クリックした項目をトグル
                if (wasActive) {{
                    item.classList.remove('active');
                }} else {{
                    item.classList.add('active');
                }}
            }});
        }});
    </script>
</body>
</html>'''
    
    def load_data(self):
        """データファイルを読み込み"""
        activist_file = Path('data/activist_data.json')
        rating_file = Path('data/manual_ratings.json')
        
        activists = []
        ratings = []
        
        if activist_file.exists():
            with open(activist_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                activists = data.get('activists', [])
        
        if rating_file.exists():
            with open(rating_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                ratings = data.get('ratings', [])
        
        return activists, ratings
    
    def generate_activist_accordion(self, activists):
        """アクティビストアコーディオンを生成"""
        if not activists:
            return '<div class="empty-state">データがありません</div>'
        
        activists = sorted(activists, key=lambda x: x['date'], reverse=True)
        
        items = []
        for i, a in enumerate(activists[:50]):
            code = a['sec_code']
            stock_name = self.get_stock_name(code)
            details = a.get('details', {})
            
            # 概要テキスト生成
            if a['is_change']:
                change = details.get('change', '')
                prev_ratio = details.get('previous_ratio', 0)
                curr_ratio = details.get('ownership_ratio', 0)
                
                change_class = 'change-positive' if curr_ratio > prev_ratio else 'change-negative'
                summary = f"<span class='{change_class}'>{change}</span> ({prev_ratio:.2f}% → {curr_ratio:.2f}%)"
            else:
                curr_ratio = details.get('ownership_ratio', 0)
                summary = f"新規取得 {curr_ratio:.2f}%"
            
            # バッジ
            badge_class = 'badge-change' if a['is_change'] else 'badge-new'
            badge_text = '変更' if a['is_change'] else '新規'
            
            # 詳細HTML
            detail_html = self.generate_activist_detail(a)
            
            item = f'''
            <div class="accordion-item">
                <div class="accordion-header">
                    <div class="accordion-main">
                        <span class="accordion-toggle">▶</span>
                        <div class="stock-info">
                            <span class="code">{code}</span>
                            <span class="stock-name">{stock_name}</span>
                        </div>
                        <div class="summary">{summary}</div>
                    </div>
                    <div>
                        <span class="badge {badge_class}">{badge_text}</span>
                    </div>
                </div>
                <div class="accordion-content">
                    <div class="accordion-inner">
                        {detail_html}
                    </div>
                </div>
            </div>
            '''
            items.append(item)
        
        return ''.join(items)
    
    def generate_activist_detail(self, activist):
        """アクティビスト詳細HTML"""
        details = activist.get('details', {})
        
        html = f'''
        <div class="detail-grid">
            <div class="detail-item">
                <div class="detail-label">提出日</div>
                <div class="detail-value">{activist['date']}</div>
            </div>
            <div class="detail-item">
                <div class="detail-label">提出者</div>
                <div class="detail-value">{activist['filer']}</div>
            </div>
            <div class="detail-item">
                <div class="detail-label">保有割合</div>
                <div class="detail-value">{details.get('ownership_ratio', 'N/A')}%</div>
            </div>
            <div class="detail-item">
                <div class="detail-label">保有株数</div>
                <div class="detail-value">{details.get('shares', 0):,}株</div>
            </div>
            <div class="detail-item">
                <div class="detail-label">保有目的</div>
                <div class="detail-value">{details.get('purpose', 'N/A')}</div>
            </div>
            <div class="detail-item">
                <div class="detail-label">提出理由</div>
                <div class="detail-value">{details.get('filing_reason', 'N/A')}</div>
            </div>
        </div>
        '''
        
        if details.get('notes'):
            html += f'''
            <div class="key-points">
                <h4>📝 備考</h4>
                <p>{details['notes']}</p>
            </div>
            '''
        
        return html
    
    def generate_rating_accordion(self, ratings):
        """レーティングアコーディオンを生成"""
        if not ratings:
            return '<div class="empty-state">データがありません</div>'
        
        ratings = sorted(ratings, key=lambda x: x['date'], reverse=True)
        
        items = []
        for r in ratings:
            code = r['code']
            stock_name = self.get_stock_name(code)
            details = r.get('details', {})
            
            # レーティング変更の判定
            prev_rating = details.get('previous_rating')
            curr_rating = r['rating']
            
            if prev_rating:
                if prev_rating == curr_rating:
                    change_type = '目標株価変更'
                    badge_class = 'badge-neutral'
                elif '買' in curr_rating or (prev_rating == '中立' and '買' in curr_rating):
                    change_type = '格上げ'
                    badge_class = 'badge-upgrade'
                else:
                    change_type = '格下げ'
                    badge_class = 'badge-downgrade'
            else:
                change_type = '新規'
                badge_class = 'badge-new'
            
            # 概要
            prev_target = details.get('previous_target')
            curr_target = r['target_price']
            upside = details.get('upside', 0)
            
            if prev_target:
                target_change = ((curr_target - prev_target) / prev_target * 100)
                change_class = 'change-positive' if target_change > 0 else 'change-negative'
                summary = f"¥{prev_target:,} → ¥{curr_target:,} <span class='{change_class}'>({target_change:+.1f}%)</span> | 上昇余地 {upside:.1f}%"
            else:
                summary = f"目標株価 ¥{curr_target:,} | 上昇余地 {upside:.1f}%"
            
            # レーティングバッジ
            rating_lower = curr_rating.lower()
            if '買' in rating_lower or 'buy' in rating_lower:
                rating_badge_class = 'badge-buy'
            elif '売' in rating_lower or 'sell' in rating_lower:
                rating_badge_class = 'badge-sell'
            else:
                rating_badge_class = 'badge-neutral'
            
            # 詳細HTML
            detail_html = self.generate_rating_detail(r)
            
            item = f'''
            <div class="accordion-item">
                <div class="accordion-header">
                    <div class="accordion-main">
                        <span class="accordion-toggle">▶</span>
                        <div class="stock-info">
                            <span class="code">{code}</span>
                            <span class="stock-name">{stock_name}</span>
                        </div>
                        <div class="summary">{summary}</div>
                    </div>
                    <div style="display: flex; gap: 8px;">
                        <span class="badge {rating_badge_class}">{curr_rating}</span>
                        <span class="badge {badge_class}">{change_type}</span>
                    </div>
                </div>
                <div class="accordion-content">
                    <div class="accordion-inner">
                        {detail_html}
                    </div>
                </div>
            </div>
            '''
            items.append(item)
        
        return ''.join(items)
    
    def generate_rating_detail(self, rating):
        """レーティング詳細HTML"""
        details = rating.get('details', {})
        
        html = f'''
        <div class="detail-grid">
            <div class="detail-item">
                <div class="detail-label">発表日</div>
                <div class="detail-value">{rating['date']}</div>
            </div>
            <div class="detail-item">
                <div class="detail-label">アナリスト/証券会社</div>
                <div class="detail-value">{rating['analyst']}</div>
            </div>
            <div class="detail-item">
                <div class="detail-label">レーティング</div>
                <div class="detail-value">{details.get('previous_rating', '-')} → {rating['rating']}</div>
            </div>
            <div class="detail-item">
                <div class="detail-label">目標株価</div>
                <div class="detail-value">¥{details.get('previous_target', 0):,} → ¥{rating['target_price']:,}</div>
            </div>
            <div class="detail-item">
                <div class="detail-label">現在株価（発表時）</div>
                <div class="detail-value">¥{details.get('current_price', 0):,}</div>
            </div>
            <div class="detail-item">
                <div class="detail-label">上昇余地</div>
                <div class="detail-value">{details.get('upside', 0):.1f}%</div>
            </div>
        </div>
        '''
        
        if details.get('reason'):
            html += f'''
            <div class="key-points">
                <h4>📊 変更理由</h4>
                <p>{details['reason']}</p>
            </div>
            '''
        
        if details.get('key_points'):
            points_html = ''.join([f'<li>{point}</li>' for point in details['key_points']])
            html += f'''
            <div class="key-points" style="margin-top: 15px;">
                <h4>💡 主要ポイント</h4>
                <ul>
                    {points_html}
                </ul>
            </div>
            '''
        
        return html
    
    def generate(self, output_file='docs/index.html'):
        """ダッシュボードHTMLを生成"""
        activists, ratings = self.load_data()
        
        # 統計計算
        unique_stocks = set()
        for a in activists:
            if a.get('sec_code'):
                unique_stocks.add(a['sec_code'])
        for r in ratings:
            if r.get('code'):
                unique_stocks.add(r['code'])
        
        # テンプレート変数
        variables = {
            'updated_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'activist_count': len(activists),
            'rating_count': len(ratings),
            'watched_stocks': len(unique_stocks),
            'activist_accordion': self.generate_activist_accordion(activists),
            'rating_accordion': self.generate_rating_accordion(ratings)
        }
        
        # HTML生成
        html = self.template.format(**variables)
        
        # ファイル出力
        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html)
        
        print(f"Dashboard generated: {output_path}")
        print(f"  - Activists: {len(activists)}")
        print(f"  - Ratings: {len(ratings)}")
        print(f"  - Stocks tracked: {len(unique_stocks)}")
        
        return output_path


if __name__ == "__main__":
    generator = DashboardGenerator()
    generator.generate()
