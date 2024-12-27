import re

def main():
    print(parse(input("HTML: ")))


def parse(s):
    try:
        matches= re.search(r'<iframe[^>]*src=["\'](?:(https|http)?://)?(?:www\.)?youtube\.com/embed/([a-zA-Z0-9_-]+)[^>]*>', s)

        if matches:
            video_id = matches.group(2)
            return 'https://youtu.be/' + video_id
        else:
            return None

    except (TypeError, ValueError):
        return None


if __name__ == "__main__":
    main()
