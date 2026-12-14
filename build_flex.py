import json, sys, os

OUT = sys.argv[1]
BASE = "https://keunetw.github.io/line-card/img/"
GOLD, GOLD_D = "#D6C3A5", "#B8995F"

def T(text, **k):
    d = {"type": "text", "text": text, "wrap": True}
    d.update(k)
    return d

def box(layout, contents, **k):
    d = {"type": "box", "layout": layout, "contents": contents}
    d.update(k)
    return d

def img(name, **k):
    d = {"type": "image", "url": BASE + name}
    d.update(k)
    return d

def btn(label, uri, light=False):
    return box("vertical", [T(label, align="center", weight="bold", size="sm",
                              color="#111111" if light else "#FFFFFF")],
               backgroundColor="#FFFFFF" if light else "#111111",
               cornerRadius="2px", paddingAll="12px",
               action={"type": "uri", "label": label[:20], "uri": uri})

def header(small, title_lines, en=None):
    c = [T(small, size="xxs", color="#8A8A8A", weight="bold")]
    if en:
        c.append(T(en, size="lg", color=GOLD, weight="bold", margin="sm"))
    c.append(T(title_lines, size="lg", color="#D9D9D9", weight="bold", margin="xs" if en else "sm"))
    return box("vertical", c, backgroundColor="#111111", height="118px",
               justifyContent="flex-end", paddingAll="18px")

LINKS = {
    "keune": "https://www.keune.com.tw/pages/%E6%96%B0%E7%9A%84%E5%88%86%E9%A0%81",
    "reviews": "https://www.deuxin.com/pages/customer-reviews",
    "about": "https://www.deuxin.com/pages/about",
    "threads": "https://www.threads.com/@amanda_girlshairtalk",
}

# ---- card 1
def stat(num, unit, label):
    return box("vertical", [
        box("baseline", [T(num, size="xl", color=GOLD, weight="bold", flex=0, wrap=False),
                         T(unit, size="xxs", color=GOLD, flex=0, margin="xs", wrap=False)]),
        T(label, size="xxs", color="#A8A8A8", margin="xs"),
    ], backgroundColor="#1F1F1F", cornerRadius="8px", paddingAll="8px", flex=1)

card1 = {
    "type": "bubble", "size": "mega",
    "body": box("vertical", [
        box("vertical", [
            img("hero.jpg", size="full", aspectMode="cover", aspectRatio="20:21", gravity="top"),
            box("vertical", [
                T("AMSTERDAM → TAIWAN", size="xxs", color=GOLD, weight="bold"),
                T("Amanda Sung", size="xxl", color="#FFFFFF", weight="bold", margin="xs"),
                T("得鈊國際｜行銷長", size="xs", color="#CFCFCF"),
            ], position="absolute", offsetBottom="0px", offsetStart="0px", offsetEnd="0px",
               paddingStart="18px", paddingEnd="18px", paddingBottom="6px", paddingTop="80px",
               background={"type": "linearGradient", "angle": "0deg",
                           "startColor": "#111111", "endColor": "#11111100"}),
        ], paddingAll="0px"),
        box("vertical", [
            box("vertical", [
                {"type": "text", "wrap": True, "size": "md", "weight": "bold", "color": "#FFFFFF",
                 "contents": [
                     {"type": "span", "text": "幫設計師放大價值，\n"},
                     {"type": "span", "text": "從沙龍產品到流行趨勢", "color": GOLD},
                     {"type": "span", "text": "，\n美業陪跑成長。"}]},
                box("horizontal", [stat("35+", "年", "深耕髮品"), stat("3", "大", "專業髮品"),
                                   stat("90+", "國", "肯葳全球")], spacing="sm", margin="lg"),
            ]),
            {"type": "text", "wrap": True, "size": "xxs", "align": "center", "color": "#8A8A8A",
             "margin": "lg", "contents": [{"type": "span", "text": "往右滑看更多 "},
                                          {"type": "span", "text": "›››", "color": GOLD}]},
        ], paddingAll="16px", paddingTop="10px", paddingBottom="0px", flex=1, justifyContent="space-between"),
    ], paddingAll="0px", backgroundColor="#111111"),
    "footer": box("vertical", [btn("認識百年肯葳", LINKS["keune"], light=True)],
                  paddingAll="14px", backgroundColor="#111111"),
}

# ---- card 2
def icrow(icon, en, zh, desc):
    return box("horizontal", [
        box("vertical", [img(icon, size="20px", aspectRatio="1:1")], width="34px", height="34px",
            cornerRadius="17px", backgroundColor="#F1F1F1", justifyContent="center",
            alignItems="center", flex=0),
        box("vertical", [T(en, size="md", color=GOLD_D, weight="bold"),
                         T(zh, size="sm", color="#111111", weight="bold"),
                         T(desc, size="sm", color="#222222", margin="xs")], paddingStart="10px"),
    ], margin="lg")

card2 = {
    "type": "bubble", "size": "mega",
    "header": header("得鈊相信", "幫設計師放大價值，\n才是我們的專業"),
    "body": box("vertical", [
        icrow("ic-product.png", "Product", "產品", "從歐盟專業髮品到 MIT 植萃香氛洗護，染燙洗護造型最完整的產品線，現場需要的一站備齊。"),
        icrow("ic-education.png", "Education", "教育", "從沙宣班剪髮助理培訓、臨店教育到年度肯葳學堂，從基礎技術打底到引領時尚潮流，你的教育我們搞定。"),
        icrow("ic-winwin.png", "Win-Win", "陪伴", "行銷業務專業陪跑，從設計師個人品牌到客製化療程規劃，一起放大收益。"),
    ], paddingAll="18px", paddingTop="4px"),
    "footer": box("vertical", [btn("看客戶分享", LINKS["reviews"])], paddingAll="14px"),
}

# ---- card 3
def chips(rows):
    return box("vertical", [box("horizontal", [box("vertical", [T(x, size="xxs", color="#222222", wrap=False)],
                                  backgroundColor="#F1F1F1", cornerRadius="4px",
                                  paddingAll="4px", paddingStart="6px", paddingEnd="6px", flex=0)
                              for x in row], spacing="xs") for row in rows], spacing="xs", margin="sm")

def brandrow(logo, text, chiplist=None, first=False):
    right = [T(text, size="sm", color="#222222")]
    if chiplist:
        right.append(chips(chiplist))
    row = box("horizontal", [
        box("vertical", [img(logo, size="full", aspectMode="fit", aspectRatio="5:2")],
            width="60px", height="38px", backgroundColor="#F4F4F4", cornerRadius="6px",
            paddingAll="6px", justifyContent="center", flex=0),
        box("vertical", right, paddingStart="10px"),
    ], margin="none" if first else "lg")
    return row

card3 = {
    "type": "bubble", "size": "mega",
    "header": header("三大品牌，接住每種需求", "從沙龍染燙護\n到居家洗護"),
    "body": box("vertical", [
        brandrow("keune.png", "1922 年阿姆斯特丹藥劑師創立",
                 [["四大染髮系統", "龐德鏈鍵護髮"], ["STYLE 文藝復興造型"], ["1922 男士系列", "胜研養護系列"]], first=True),
        {"type": "separator", "margin": "lg", "color": "#E6E6E6"},
        brandrow("soufle.png", "MIT 植萃香氛洗護，從台灣濕熱天氣的頭皮困擾出發，讓每次洗頭都是放鬆的時刻。"),
        {"type": "separator", "margin": "lg", "color": "#E6E6E6"},
        brandrow("cloudm.png", "顛覆你對燙髮藥水的想像：日韓配方縮時燙，兼顧髮質與體驗。",
                 [["CA 調配燙", "雙還原劑"], ["Smart 庫存管理"]]),
    ], paddingAll="18px"),
    "footer": box("vertical", [btn("認識我們", LINKS["about"])], paddingAll="14px"),
}

# ---- card 4
def partner(en, zh, desc, first=False):
    return box("vertical", [T(en, size="md", color=GOLD_D, weight="bold"),
                            T(zh, size="sm", color="#111111", weight="bold"),
                            T(desc, size="sm", color="#222222", margin="xs")],
               margin="none" if first else "lg")

sep = {"type": "separator", "margin": "lg", "color": "#E6E6E6"}
card4 = {
    "type": "bubble", "size": "mega",
    "header": header("一起把事情做大", "我在找的夥伴", en="Partner"),
    "body": box("vertical", [
        partner("Global", "國際髮品品牌", "我們引進你的品牌，也把我們的品牌帶進你的市場。", True), sep,
        partner("Therapeutic", "療癒與生活空間", "女性選品、舒壓空間、民宿、瑜伽館，導入抒馥植萃香氛洗護。"), sep,
        partner("Sales", "中南部業務夥伴", "一起擴大台灣沙龍通路，打造高效率的業務團隊。"), sep,
        partner("Growth", "成長型團隊", "電商與生活風格通路、品牌行銷與 AI、新創團隊。想聊傳統代理怎麼數位轉型，也歡迎。"),
    ], paddingAll="18px"),
    "footer": box("vertical", [btn("找我聊聊｜Threads 脆上見", LINKS["threads"])], paddingAll="14px"),
}

# 卡 2–4 加淡金色邊框：LINE 的卡片本身不能加框，所以把上中下三段包進一個有框的方塊
BORDER = "#E3D3B5"
def framed(card):
    head, body, foot = card.pop("header"), card.pop("body"), card.pop("footer")
    body["flex"] = 1
    card["body"] = box("vertical", [
        box("vertical", [head, body, foot], borderWidth="2px", borderColor=BORDER,
            cornerRadius="17px", flex=1, backgroundColor="#FFFFFF"),
    ], paddingAll="0px")
    return card

for c in (card2, card3, card4):
    framed(c)

msg = {"type": "flex", "altText": "Amanda｜得鈊國際 電子名片",
       "contents": {"type": "carousel", "contents": [card1, card2, card3, card4]}}
json.dump(msg, open(os.path.join(OUT, "flex.json"), "w"), ensure_ascii=False, indent=1)
print(len(json.dumps(msg, ensure_ascii=False).encode()), "bytes")
