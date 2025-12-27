#!/usr/bin/env python3
"""
CLOVA Voice TTS Premium 더빙 프로그램
- 텍스트 파일을 읽어서 음성 파일(MP3)로 변환
- Naver Cloud Platform CLOVA Voice API 사용
"""

import os
import sys
import requests
import time
from pathlib import Path


class ClovaDubbing:
    """CLOVA Voice TTS API 클라이언트"""

    # TTS Premium API 엔드포인트
    API_URL = "https://naveropenapi.apigw.ntruss.com/tts-premium/v1/tts"

    # 사용 가능한 음성 목록 (일부)
    SPEAKERS = {
        # 한국어 여성
        "nara": "아라 (한국어, 여성)",
        "nmijin": "미진 (한국어, 여성)",
        "njiyun": "지윤 (한국어, 여성)",
        "nsujin": "수진 (한국어, 여성)",
        "njinho": "진호 (한국어, 남성)",
        "njihun": "지훈 (한국어, 남성)",
        "njooahn": "주안 (한국어, 남성)",
        "nseonghoon": "성훈 (한국어, 남성)",
        # Pro 버전 (고품질)
        "vdain": "다인 Pro (한국어, 여성)",
        "vhyeri": "혜리 Pro (한국어, 여성)",
        "vyuna": "유나 Pro (한국어, 여성)",
        "vmikyung": "미경 Pro (한국어, 여성)",
        "vdaeseong": "대성 Pro (한국어, 남성)",
        "vdonghyun": "동현 Pro (한국어, 남성)",
        "vgoeun": "고은 Pro (한국어, 여성)",
        "vhajoon": "하준 Pro (한국어, 남성)",
        "vjiwon": "지원 Pro (한국어, 여성)",
        "vminsang": "민상 Pro (한국어, 남성)",
        "vminseo": "민서 Pro (한국어, 여성)",
        "vyounghoon": "영훈 Pro (한국어, 남성)",
    }

    def __init__(self, client_id: str, client_secret: str):
        self.client_id = client_id
        self.client_secret = client_secret
        self.headers = {
            "X-NCP-APIGW-API-KEY-ID": client_id,
            "X-NCP-APIGW-API-KEY": client_secret,
            "Content-Type": "application/x-www-form-urlencoded"
        }

    def text_to_speech(
        self,
        text: str,
        speaker: str = "vminsang",
        volume: int = 0,
        speed: int = 0,
        pitch: int = 0,
        audio_format: str = "mp3"
    ) -> bytes:
        """
        텍스트를 음성으로 변환

        Args:
            text: 변환할 텍스트 (최대 2000자)
            speaker: 음성 종류
            volume: 볼륨 (-5 ~ 5)
            speed: 속도 (-5 ~ 5)
            pitch: 피치 (-5 ~ 5)
            audio_format: 출력 형식 (mp3, wav)

        Returns:
            음성 데이터 (bytes)
        """
        if len(text) > 2000:
            raise ValueError(f"텍스트가 너무 깁니다: {len(text)}자 (최대 2000자)")

        data = {
            "speaker": speaker,
            "text": text,
            "volume": str(volume),
            "speed": str(speed),
            "pitch": str(pitch),
            "format": audio_format
        }

        response = requests.post(self.API_URL, headers=self.headers, data=data)

        if response.status_code == 200:
            return response.content
        else:
            error_msg = f"API 오류: {response.status_code}"
            try:
                error_detail = response.json()
                error_msg += f" - {error_detail}"
            except:
                error_msg += f" - {response.text}"
            raise Exception(error_msg)

    def convert_file(
        self,
        input_path: str,
        output_path: str,
        speaker: str = "vminsang",
        volume: int = 0,
        speed: int = 0,
        pitch: int = 0
    ):
        """
        텍스트 파일을 음성 파일로 변환

        긴 텍스트는 2000자 단위로 분할하여 처리
        """
        # 텍스트 파일 읽기
        with open(input_path, 'r', encoding='utf-8') as f:
            text = f.read().strip()

        if not text:
            print(f"  건너뜀: 빈 파일")
            return

        # 2000자 이하면 바로 변환
        if len(text) <= 2000:
            audio_data = self.text_to_speech(text, speaker, volume, speed, pitch)
            with open(output_path, 'wb') as f:
                f.write(audio_data)
            return

        # 2000자 초과시 분할 처리
        chunks = self._split_text(text, 2000)
        audio_parts = []

        for i, chunk in enumerate(chunks):
            print(f"    청크 {i+1}/{len(chunks)} 처리 중...")
            audio_data = self.text_to_speech(chunk, speaker, volume, speed, pitch)
            audio_parts.append(audio_data)
            time.sleep(0.5)  # API 호출 간격

        # MP3 파일 병합
        self._merge_audio_files(audio_parts, output_path)

    def _split_text(self, text: str, max_length: int) -> list:
        """텍스트를 문장 단위로 분할"""
        chunks = []
        current_chunk = ""

        # 문장 단위로 분리 (마침표, 물음표, 느낌표 기준)
        sentences = []
        current_sentence = ""

        for char in text:
            current_sentence += char
            if char in '.!?。':
                sentences.append(current_sentence.strip())
                current_sentence = ""

        if current_sentence.strip():
            sentences.append(current_sentence.strip())

        # 문장들을 청크로 묶기
        for sentence in sentences:
            if len(current_chunk) + len(sentence) + 1 <= max_length:
                if current_chunk:
                    current_chunk += " "
                current_chunk += sentence
            else:
                if current_chunk:
                    chunks.append(current_chunk)
                # 문장 자체가 max_length보다 길면 강제 분할
                if len(sentence) > max_length:
                    for j in range(0, len(sentence), max_length):
                        chunks.append(sentence[j:j+max_length])
                    current_chunk = ""
                else:
                    current_chunk = sentence

        if current_chunk:
            chunks.append(current_chunk)

        return chunks

    def _merge_audio_files(self, audio_parts: list, output_path: str):
        """MP3 파일들을 하나로 병합 (간단한 연결)"""
        with open(output_path, 'wb') as f:
            for part in audio_parts:
                f.write(part)


def process_directory(
    dubbing: ClovaDubbing,
    input_dir: str,
    output_dir: str,
    speaker: str = "vminsang"
):
    """디렉토리 내 모든 텍스트 파일 처리"""
    input_path = Path(input_dir)
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    txt_files = sorted(input_path.glob("*.txt"))

    if not txt_files:
        print(f"텍스트 파일이 없습니다: {input_dir}")
        return

    print(f"\n총 {len(txt_files)}개 파일 처리 시작")
    print(f"음성: {dubbing.SPEAKERS.get(speaker, speaker)}")
    print("=" * 50)

    for txt_file in txt_files:
        mp3_file = output_path / f"{txt_file.stem}.mp3"
        print(f"\n처리 중: {txt_file.name} → {mp3_file.name}")

        try:
            dubbing.convert_file(str(txt_file), str(mp3_file), speaker=speaker)
            print(f"  완료!")
        except Exception as e:
            print(f"  오류: {e}")

    print("\n" + "=" * 50)
    print("모든 파일 처리 완료!")
    print(f"결과: {output_path}")


def main():
    # API 인증 정보
    CLIENT_ID = "hyt4hgb535"
    CLIENT_SECRET = "nNTlKOubhFP5UN0rld2hRTxQS9e9s6EixyJAjrDs"

    # 경로 설정
    base_dir = Path(__file__).parent.parent
    input_dir = base_dir / "data" / "1" / "text" / "교정완료"
    output_dir = base_dir / "data" / "1" / "audio"

    # 음성 설정 (사용 가능: nara, njiyun, nmijin, njihun, njinho, nminsang 등)
    SPEAKER = "nminsang"  # 민상 (남성)

    print("=" * 50)
    print("CLOVA Voice 더빙 프로그램")
    print("=" * 50)
    print(f"입력 폴더: {input_dir}")
    print(f"출력 폴더: {output_dir}")
    print(f"음성: {ClovaDubbing.SPEAKERS.get(SPEAKER, SPEAKER)}")

    # 더빙 클라이언트 생성
    dubbing = ClovaDubbing(CLIENT_ID, CLIENT_SECRET)

    # 처리 시작
    process_directory(dubbing, str(input_dir), str(output_dir), speaker=SPEAKER)


if __name__ == "__main__":
    main()
