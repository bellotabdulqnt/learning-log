import re


def main():
    print(parse(input("HTML: ")))


def parse(s):
    try:
        ytembed = re.search(r"^(?:<iframe)[^>]* (?:\bsrc=\"https?://)((?:www\.)?youtube\.com/embed/[\w-]{11})\".*\>(?:</iframe>)$", s)
        ytlink = re.sub(r"(?:www\.)?youtube\.com/embed", "youtu.be", ytembed.group(1))
        return f"https://{ytlink}"
    except AttributeError:
        return None


if __name__ == "__main__":
    main()