# pip install ollama pydantic

import ollama
from pydantic import BaseModel, Field

# 1. 抽出する専門用語の構造をPydanticで定義
# Field(description=...)の文章もプロンプトの一部としてモデルに渡す
class TechnicalTerm(BaseModel): 
    term: str = Field(description="抽出された専門用語")
    category: str = Field(description="用語の分野・カテゴリ（例: 医療, IT, 法律, 金融など）")
    explanation: str = Field(description="文章の文脈に基づいた簡潔な説明")

class ExtractionResult(BaseModel):
    terms: list[TechnicalTerm] = Field(description="テキストから抽出された専門用語のリスト")

def extract_technical_terms(text: str) -> ExtractionResult:
    prompt = f"""
以下のテキストから、一般用語ではなく特定の専門分野で使われる「専門用語」のみを抽出し、JSON形式で出力してください。

# 対象テキスト
{text}
"""
    # 2. OllamaのStructured Outputsにスキーマを指定して実行
    response = ollama.chat(
        model="qwen3:8b",
        messages=[{"role": "user", "content": prompt}],
        format=ExtractionResult.model_json_schema(),  
        options={
            "temperature": 0,  # 出力のばらつきを抑えるため0を推奨
        },
    )

    # 3. 返却されたJSON文字列をPydanticモデルにパースして検証
    return ExtractionResult.model_validate_json(response.message.content)

# --- 実行例 ---
if __name__ == "__main__":
    sample_text = (
        "高齢者の使用を考慮した引戸の操作性の計測・評価のための実物大実験装置の開発と評価"
        "足指マウス開発にむけての基礎的検討―母指の運動特性―"
        "血液検査用マイクロ流体デバイスの作製"
        "複数皮質活動の動的イメージングのためのfMRI-MEG統合解析法"
        "低侵襲心臓外科手術用リアルタイム三次元超音波Integral Videography"
        "業務スケジューリングからみた看護業務属性の検討"
        "指タップ加速度計側システムの開発とパーキンソン病診断支援への応用"
        "パラレルワイヤ駆動システムと繰返し学習制御を用いた生体部位の他動的軌道追従の実験的検証"
        "LAMP法と導電性中空糸膜を利用したウイルス検査法におけるウシ血清個体差の影響"
    )

    result = extract_technical_terms(sample_text)

    for item in result.terms:
        print(f"Term: {item.term}")
        print(f"カテゴリ: {item.category}")
        print(f"理由: {item.explanation}")
        print("#" * 8)

# python ollama_pydantic.py 

# 出力例（時間がかかる）
"""
Term: マイクロ流体デバイス
カテゴリ: 医療機器・バイオテクノロジー
理由: 微小流体を扱うデバイスで、血液検査などの分野で使用される
########
Term: fMRI-MEG統合解析法
カテゴリ: 脳科学・画像診断
理由: fMRI（機能的MRI）とMEG（脳磁計測）を統合した解析手法
########
Term: リアルタイム三次元超音波
カテゴリ: 医療画像診断
理由: 手術中にリアルタイムで三次元的に画像を取得する超音波技術
########
Term: Integral Videography
カテゴリ: 画像処理・動態解析
理由: 動的な物体の姿勢や動きを高精度に記録する画像技術
########
Term: 指タップ加速度計側システム
カテゴリ: 運動解析・医療機器
理由: 指のタップ動作を測定する加速度計を備えたシステム
########
Term: パラレルワイヤ駆動システム
カテゴリ: ロボティクス・制御工学
理由: 複数のワイヤーで駆動する精密な動作制御システム
########
Term: 繰返し学習制御
カテゴリ: 制御工学・機械学習
理由: 動作を繰り返し学習して最適化する制御アルゴリズム
########
Term: LAMP法
カテゴリ: 分子生物学・検査技術
理由: 等温条件下で迅速にDNAを増幅する検査法
########
Term: 導電性中空糸膜
カテゴリ: 材料科学・バイオセンサー
理由: 電気伝導性を持つ中空糸状の膜材料
########
Term: ウシ血清個体差
カテゴリ: 動物医学・バイオマーカー
理由: ウシの血清中に存在する個体特異的な生体指標
"""