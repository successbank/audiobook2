#!/usr/bin/env python3
"""각 남성 음성 샘플 생성"""

import requests
from pathlib import Path

API_URL = "https://naveropenapi.apigw.ntruss.com/tts-premium/v1/tts"
CLIENT_ID = "hyt4hgb535"
CLIENT_SECRET = "nNTlKOubhFP5UN0rld2hRTxQS9e9s6EixyJAjrDs"

headers = {
    "X-NCP-APIGW-API-KEY-ID": CLIENT_ID,
    "X-NCP-APIGW-API-KEY": CLIENT_SECRET,
    "Content-Type": "application/x-www-form-urlencoded"
}

# 남성 음성 목록
male_speakers = [
    ("njihun", "지훈"),
    ("njinho", "진호"),
    ("njooahn", "주안"),
    ("nseonghoon", "성훈"),
]

sample_text = "안녕하세요. 2025년 고졸채용기업 지원정책 안내입니다. 이 음성은 테스트 샘플입니다."

output_dir = Path(__file__).parent.parent / "data" / "1" / "audio" / "samples"
output_dir.mkdir(parents=True, exist_ok=True)

print("남성 음성 샘플 생성 중...\n")

for speaker_id, speaker_name in male_speakers:
    print(f"  {speaker_name} ({speaker_id})...", end=" ")

    data = {
        "speaker": speaker_id,
        "text": sample_text,
        "volume": "0",
        "speed": "0",
        "pitch": "0",
        "format": "mp3"
    }

    try:
        response = requests.post(API_URL, headers=headers, data=data)
        if response.status_code == 200:
            output_file = output_dir / f"sample_{speaker_id}_{speaker_name}.mp3"
            with open(output_file, 'wb') as f:
                f.write(response.content)
            print("✓")
        else:
            print(f"✗ (지원안됨)")
    except Exception as e:
        print(f"✗ ({e})")

print(f"\n샘플 저장 위치: {output_dir}")
