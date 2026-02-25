"""
EDINET APIから大量保有報告を取得するスクリプト
"""
import requests
import json
from datetime import datetime, timedelta
import time

class EDINETFetcher:
    """EDINET APIからアクティビスト情報を取得"""
    
    BASE_URL = "https://disclosure2.edinet-fsa.go.jp/api/v2"
    
    def __init__(self):
        self.session = requests.Session()
    
    def get_documents(self, date, doc_type=2):
        """
        指定日の書類一覧を取得
        
        Args:
            date: 取得日 (YYYY-MM-DD)
            doc_type: 書類種別 (2=大量保有報告書)
        """
        url = f"{self.BASE_URL}/documents.json"
        params = {
            "date": date,
            "type": doc_type
        }
        
        try:
            response = self.session.get(url, params=params, timeout=30)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error fetching documents for {date}: {e}")
            return None
    
    def parse_activist_reports(self, data):
        """大量保有報告書を解析してアクティビスト情報を抽出"""
        activists = []
        
        if not data or 'results' not in data:
            return activists
        
        for doc in data['results']:
            # 大量保有報告書のみ
            if '大量保有報告書' not in doc.get('docDescription', ''):
                continue
            
            # 変更報告書かどうか
            is_change = '変更報告書' in doc.get('docDescription', '')
            
            activist = {
                'date': doc.get('submitDateTime', '')[:10],
                'filer': doc.get('filerName', ''),
                'company': doc.get('issuerEdinetCode', ''),
                'sec_code': doc.get('secCode', ''),
                'doc_id': doc.get('docID', ''),
                'is_change': is_change,
                'description': doc.get('docDescription', '')
            }
            
            activists.append(activist)
        
        return activists
    
    def fetch_recent_activists(self, days=5):
        """
        過去N営業日のアクティビスト動向を取得
        
        Args:
            days: 遡る日数
        """
        all_activists = []
        
        for i in range(days):
            target_date = datetime.now() - timedelta(days=i)
            date_str = target_date.strftime("%Y-%m-%d")
            
            print(f"Fetching data for {date_str}...")
            data = self.get_documents(date_str)
            
            if data:
                activists = self.parse_activist_reports(data)
                all_activists.extend(activists)
                print(f"  Found {len(activists)} activist reports")
            
            # API負荷軽減
            time.sleep(1)
        
        return all_activists
    
    def get_document_detail(self, doc_id):
        """
        書類の詳細情報を取得（保有割合などの詳細）
        
        注意: 実際の保有割合はPDF内にあり、パースには別途処理が必要
        """
        url = f"{self.BASE_URL}/documents/{doc_id}"
        
        try:
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            return response.content
        except Exception as e:
            print(f"Error fetching document {doc_id}: {e}")
            return None


def main():
    """メイン処理"""
    print("=== EDINET Activist Tracker ===")
    print(f"Start time: {datetime.now()}")
    
    # データ取得
    fetcher = EDINETFetcher()
    activists = fetcher.fetch_recent_activists(days=5)
    
    # データ保存
    output = {
        'updated_at': datetime.now().isoformat(),
        'total_reports': len(activists),
        'activists': activists
    }
    
    with open('data/activist_data.json', 'w', encoding='utf-8') as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
    
    print(f"\nTotal reports found: {len(activists)}")
    print(f"Data saved to: data/activist_data.json")
    
    # サマリー表示
    if activists:
        print("\n=== Recent Activist Reports ===")
        for a in activists[:10]:  # 最新10件
            print(f"{a['date']} | {a['filer'][:20]:20} | {a['sec_code']} | {'変更' if a['is_change'] else '新規'}")


if __name__ == "__main__":
    main()
