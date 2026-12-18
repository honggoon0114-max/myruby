"""진입점: 주제 모듈을 골라 영상 제작 파이프라인을 실행한다."""
import argparse

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--topic", default="cheongyak")
    p.add_argument("--dry-run", action="store_true", help="수집과 대본까지만 확인")
    args = p.parse_args()
    print(f"topic={args.topic} dry_run={args.dry_run}")
    # TODO: sources -> script -> media -> render 순서로 연결

if __name__ == "__main__":
    main()
