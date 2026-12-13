import type { ArticleTranslation, BlogImage } from "@/lib/blog/types";

/**
 * Japanese version of "What Is the Loomis Method?" (ルーミス式（ルーミス法）とは).
 * A localized adaptation of the English text in ./index.ts, not a new
 * article: same sections, same construction facts (checked against Andrew
 * Loomis, Drawing the Head and Hands (1956), Plates 1-3, 7 and 18:
 * docs/editorial/loomis-method/accuracy-review.md), same images with Japanese
 * labels. It is the `ja` translation of the same entry (hreflang en <-> ja).
 *
 * Plan: JAPAN-PUBLISHING-PLAN-2026-12.md §5.1 (outline, title, slug) and §6.1
 * (diagrams). Japanese standards: docs/editorial/standards.md, section 9.
 * Native Japanese review still open (terms, readability, the Japanese title
 * of the book): see the Draft PR description.
 *
 * Images: the English diagrams re-rendered with Japanese labels by
 * scripts/loomis-diagrams.py --lang ja and scripts/loomis-overview.py --lang ja
 * (same geometry; the English files still match frozen.sha256).
 *
 * publishedAt = UTC date of the production deploy. If the merge happens on a
 * later day, update it to that day.
 */

const DIR = "/blog/loomis-shiki";

const png = (name: string, width: number, height: number, alt: string): BlogImage => ({
  src: `${DIR}/${name}.png`,
  alt,
  width,
  height,
});

const images = {
  hero: png(
    "loomis-shiki-head-construction-hero",
    2400,
    1260,
    "ルーミス式で正面・斜め・横顔の頭を組み立てた図。球の側面を赤で囲み、中心線、眉・鼻・あごの線、あご先までのあごの輪郭を描いている",
  ),
  sheet: png(
    "loomis-shiki-head-construction-front-three-quarter-profile",
    2400,
    1500,
    "ルーミス式の頭のアタリをまとめた図。同じ頭を正面・斜め・横顔で並べ、髪の生え際、眉の線、鼻の線、あごの線が3つの頭を横切り、側面を赤で囲んでいる",
  ),
  ball: png(
    "loomis-shiki-cranium-ball-and-side-plane",
    2000,
    1250,
    "「頭蓋の球」と書かれたただの円と、矢印の先で同じ球を斜めに向けた図。球の横を切り落とした楕円の側面が灰色で塗られ、赤で囲まれている",
  ),
  sidePlane: png(
    "loomis-shiki-side-plane-front-three-quarter-profile",
    2400,
    1300,
    "3つの向きで見た側面。正面では球の両端の細いカーブ、斜めでははっきりした楕円、横顔では円になり、耳は側面の中央のすぐ後ろにある",
  ),
  thirds: png(
    "loomis-shiki-front-view-guidelines-facial-thirds",
    1600,
    2000,
    "正面の頭に赤で引いた髪の生え際、眉の線、鼻の線、あごの線。線のあいだの3つの間隔に1/3の印があり、あごの線は球より下にある",
  ),
  jaw: png(
    "loomis-shiki-jaw-construction-front-and-profile",
    2000,
    1250,
    "正面と横顔で見たあごの組み立て。赤いあごの輪郭が頭の側面から下り、エラ（あごの角）で曲がって、あごの線の上であご先に届く。横顔では耳がその後ろにある",
  ),
  tilt: png(
    "loomis-shiki-head-tilted-up-and-down",
    2000,
    2300,
    "同じ頭を上に向けた場合と下に向けた場合を、斜めの向きと、動かない首の上の横向きで描いた図。上を向くと眉と鼻の線は山なりに曲がり、下を向くと下にたわむ",
  ),
  centerLine: png(
    "loomis-shiki-mistake-straight-center-line",
    2000,
    1250,
    "斜めを向いた頭の失敗例と修正例。まっすぐ縦に引いた中心線に赤いバツ、球に沿って曲がり鼻を通る中心線に緑のチェックが付いている",
  ),
  chin: png(
    "loomis-shiki-mistake-chin-on-the-ball",
    2000,
    1250,
    "正面の頭の失敗例と修正例。あごを球の輪郭で閉じて顔の下半分が短くなった図に赤いバツ、あご先を鼻の線から1単位下、球より下に置いた図に緑のチェックが付いている",
  ),
  overview: png(
    "loomis-shiki-at-a-glance-overview",
    2400,
    3000,
    "ひと目でわかるルーミス式：番号付きの6つの図を2列に並べた一覧。頭蓋の球、側面、眉・鼻・あごの線、あごとエラ、頭の傾き、正面・斜め・横顔の全体のアタリ",
  ),
};

const ja: ArticleTranslation = {
  slug: "loomis-shiki",
  title: "ルーミス式（ルーミス法）とは？頭の描き方を図解で解説",
  description:
    "ルーミス式（ルーミス法）は、頭を球と平らな側面で組み立てる描き方です。正面・斜め・横顔のアタリの取り方、顔の三分割、よくある失敗を図で解説します。",
  excerpt:
    "頭蓋の球、側面、数本のガイド線。アンドリュー・ルーミスの頭の組み立て方と、どの角度の頭でも描けるようになる理由を図で説明します。",
  status: "published",
  publishedAt: "2026-12-13",
  heroImage: images.hero,
  socialImage: {
    src: `${DIR}/loomis-shiki-og.png`,
    alt: "ルーミス式で正面・斜め・横顔の頭を組み立てた図",
    width: 1200,
    height: 630,
  },
  body: [
    {
      type: "paragraph",
      text: "ルーミス式（ルーミス法とも呼ばれます）は、頭をまず単純な形で組み立ててから描く方法です。頭蓋を表す球、平らな左右の側面、あご、そして眉・鼻・あごの位置を示す数本のガイド線。目や鼻、口を描くのは、このアタリができてからです。この記事では、組み立ての各パーツが何のためにあるのか、そして同じ線を使って横を向いた頭や傾いた頭をどう描くのかを、図を見ながら説明します。",
    },

    { type: "heading", level: 2, text: "アンドリュー・ルーミスとは" },
    {
      type: "paragraph",
      text: "ルーミス式の名前は、アメリカのイラストレーター、アンドリュー・ルーミス（1892〜1959年）に由来します。ルーミスは何冊もの教本を通して絵の描き方を教えました。頭の組み立て方をいちばん詳しく説明しているのは『Drawing the Head and Hands』（1956年、邦訳『やさしい顔と手の描き方』）です。同書のまえがきでは、以前の著書『Fun with a Pencil』（1939年）も同じ考え方で書いたと述べています。",
    },
    {
      type: "paragraph",
      text: "この組み立て方は、今も絵の教室やオンライン講座で教えられていますが、簡略化したり手を加えたりした形で紹介されることがよくあります。そのため、ルーミス式の解説どうしでも線の位置が一致しないことがあります。この記事は『Drawing the Head and Hands』の寸法に沿って説明し、よく見かける教え方と違う点はその都度ふれます。",
    },

    { type: "heading", level: 2, text: "ルーミス式で頭を描く理由" },
    {
      type: "paragraph",
      text: "顔のバランスの狂いは、まだ球と数本の薄い線しか描いていない段階で直すのがいちばん簡単です。ルーミス式では、細かい部分を描き込む前に、頭の大きさ、向き、バランスを先に決めます。",
    },

    { type: "heading", level: 2, text: "ルーミス式の頭のパーツ" },
    {
      type: "image",
      image: images.sheet,
      caption: "同じアタリを3つの向きで見た図。球も側面もガイド線も、頭と一緒に回ります。",
    },

    { type: "heading", level: 3, text: "1. 頭蓋の球" },
    {
      type: "paragraph",
      text: "まず円を描きます。この円は頭全体ではなく、頭蓋（頭の骨の丸い上の部分）を表しています。顔とあごは、この球の下に続きます。あとで調整するので、薄く、軽い線で描いてください。何本か線が重なってもかまいません。",
    },
    {
      type: "image",
      image: images.ball,
      caption: "頭蓋の球と、その横を平らに切り落とした同じ球。",
    },

    { type: "heading", level: 3, text: "2. 側面" },
    {
      type: "paragraph",
      text: "頭蓋は球よりも左右の幅が狭いので、ルーミスは球の両側を平らに「切り落とし」ます。図の上では、この切り口は球の横にある楕円（または円）になります。どれだけ見えるかは、頭の向きで変わります。",
    },
    {
      type: "list",
      items: [
        "**正面：** 側面はほとんど見えず、輪郭の近くの細いカーブになります。",
        "**斜め：** 片方の側面がはっきりした楕円として見えます。",
        "**横顔：** 側面がこちらを向き、円になります。",
      ],
    },
    {
      type: "paragraph",
      text: "側面は、頭がどちらを向いているかを知るいちばんの手がかりです。耳の位置も教えてくれます。側面の中央に縦の線を引くと、耳はそのすぐ後ろ、眉の線と鼻の線（どちらも下で説明します）のあいだに付きます。",
    },
    {
      type: "image",
      image: images.sidePlane,
      caption: "側面がどれだけ見えるかで、頭がどこまで回っているかがわかります。耳は側面の中央のすぐ後ろです。",
    },

    { type: "heading", level: 3, text: "3. 中心線" },
    {
      type: "paragraph",
      text: "顔の真ん中に、球のてっぺんから球の下、あご先が来るあたりまで線を引きます。顔を左右に分ける中心線です。丸い形の表面にある線なので、頭が横を向くと曲がり、頭が傾くと一緒に傾きます。あとから描くパーツは、すべてこの線を中心に置きます。",
    },

    { type: "heading", level: 3, text: "4. 眉・鼻・あごの線と顔の三分割" },
    {
      type: "paragraph",
      text: "中心線に、4本の横のガイド線を交差させます。",
    },
    {
      type: "list",
      items: [
        "**眉の線：** 眉が来る高さです。ルーミスは、赤道のように球のほぼ真ん中に引いています。目はそのすぐ下です。",
        "**髪の生え際：** 額のいちばん上です。眉の線と球のてっぺんの、ほぼ中間にあります。",
        "**鼻の線：** 鼻の下の位置です。額の長さ（髪の生え際から眉の線まで）を測り、同じ長さを中心線に沿って眉の線から下に取ります。すると鼻の線は、球の下端より上、球の内側に来ます。",
        "**あごの線：** 鼻の線から、さらに同じ長さだけ下です。球より下になります。",
      ],
    },
    {
      type: "paragraph",
      text: "つまりルーミスの組み立てでは、髪の生え際から眉、眉から鼻の下、鼻の下からあご先までの3つの間隔が同じ長さになります。これが顔の三分割です。",
    },
    {
      type: "image",
      image: images.thirds,
      caption: "顔の三分割は出発点です。描いている実際の顔を測って調整してください。",
    },
    {
      type: "paragraph",
      text: "多くの解説では、髪の生え際と鼻の線を側面の円の上端と下端に合わせています。これは教えるための近道で、本に書かれたルールではありません。同じ結果になるのは、側面の円を球の幅のおよそ3分の2の大きさで描いたときだけです。円がそれより大きかったり小さかったりするときは、中心線に沿って三分割を測ってください。",
    },
    {
      type: "paragraph",
      text: "実際の顔は一人ひとり違うので、多くの解説（私たちの記事も含めて）は、描く顔に合わせてこれらの線を動かしています。三分割は、絵が従うべきルールではなく、見比べて確かめるための目安として使ってください。",
    },

    { type: "heading", level: 3, text: "5. あごとエラ" },
    {
      type: "paragraph",
      text: "あごは、頭の側面の前後のほぼ中ほど、耳のすぐ前に付いています。正面から見ると、左右のあごの輪郭は頭の側面から下りてきて、エラ（あごの角）で向きを変え、中心線の上のあご先で合わさります。横顔では、あごの輪郭は耳の前からエラまで下り、そこから前に向かってあご先まで進みます。",
    },
    {
      type: "image",
      image: images.jaw,
      caption: "正面と横顔のあご。どちらの向きでも、同じあごの線で終わります。",
    },

    { type: "heading", level: 2, text: "斜め・横顔の頭の描き方" },
    {
      type: "paragraph",
      text: "ルーミス式がいちばん役に立つのはここです。ガイド線はすべて球の上に描かれているので、球を回せば頭が回り、線もすべてついてきます。",
    },
    {
      type: "paragraph",
      text: "**左右を向くとき：** 中心線は頭が向いた側へ寄り、球に沿って曲がります。奥の側面は見えなくなり、手前の側面は楕円として大きく見えてきます。",
    },
    {
      type: "paragraph",
      text: "球を3つ並べて描いてみてください。1つは正面、1つは少し回した向き、1つは横顔です。ほかのものを描き足す前に、それぞれに側面と中心線を入れます。",
    },

    { type: "heading", level: 2, text: "頭が上下に傾いたとき" },
    {
      type: "list",
      items: [
        "**上を向く：** 顔の前の部分が上がるので、眉・鼻・あごの線は真ん中が持ち上がり、山なりに曲がります。あごの下側が多く見えるようになります。",
        "**下を向く：** 線は真ん中が下がり、お椀のようにたわみます。頭の上の部分が多く見えるようになります。",
      ],
    },
    {
      type: "image",
      image: images.tilt,
      caption:
        "上を向くとガイド線は山なりに、下を向くと下にたわみます。下段の横向きの図では、水平の点線と比べると傾きがわかります。首は動かず、頭がその上で回っています。",
    },

    { type: "heading", level: 2, text: "よくある失敗と直し方" },
    {
      type: "list",
      items: [
        "**横を向いた頭に、まっすぐな中心線を引く。** 頭が回っているときは、中心線も球に沿って曲がります。まっすぐな線のままだと、顔が頭に貼り付けたように見えます。",
        "**側面を反対側に描く。** 見えている側面は、いつも頭が向いている方向と反対側にあります。耳を描く前に、お手本と見比べて確かめてください。",
        "**球を頭全体として描く。** 顔とあごは球の下まで続きます。あご先を円の上に描くと、顔が短くなりすぎます。",
        "**顔ではなく図に合わせる。** 三分割は平均です。お手本を測って、線を動かしてください。",
        "**どの顔も同じに見える。** 組み立てだけで描いた頭は、どれも似たような顔になりがちです。ルーミス式は形をとるために使い、パーツは実際に見えるとおりに描きましょう。",
      ],
    },
    {
      type: "image",
      image: images.centerLine,
      caption:
        "回った頭では、中心線は球に沿って曲がります。真ん中にまっすぐ引くと、パーツが顔からずれてしまいます。",
    },
    {
      type: "image",
      image: images.chin,
      caption:
        "あご先は、鼻の線から1単位下、球より下に来ます。あごを球の上で閉じると、顔の下半分が短くなりすぎます。",
    },

    { type: "heading", level: 2, text: "ルーミス式は初心者に向いている？" },
    {
      type: "paragraph",
      text: "多くの初心者にとって、始めやすい方法です。複雑な形をいくつかの単純な形に分けて1つずつ確かめられますし、パーツを写すだけでは難しい、いろいろな角度の頭を描く手がかりになります。ただし、限界も知っておくと役に立ちます。あくまで単純化した方法で、バランスは理想化されていて、本人に似せることについてはほとんど教えてくれません。頭の組み立て方はほかにもあり、顔のパーツをつなぐ流れるような線（リズム）に注目するフランク・ライリーの方法（ライリーメソッド）や、頭を平面の集まりとしてとらえるアサロヘッドのような模型もあります。いくつかを組み合わせて使う人も多くいます。",
    },

    { type: "heading", level: 2, text: "ルーミス式は古い方法？" },
    {
      type: "paragraph",
      text: "古い方法ですが、解決しようとしている問題は今も変わりません。細かい部分の前に、頭の形と向きを正しくとらえることです。だからこそ、今も教えられています。変わったのは学び方のほうです。今は正確な寸法の決まりとしてではなく、すばやく形をとるための目安として、ゆるやかに使う人が多くなっています。",
    },

    { type: "heading", level: 2, text: "ひと目でわかるルーミス式" },
    {
      type: "paragraph",
      text: "6つのパーツを、描く順番に1枚にまとめました。練習するときに、紙の横に置いておいてください。",
    },
    {
      type: "image",
      image: images.overview,
      caption:
        "6つの図で見るルーミス式。[原寸の一覧を開く](https://sketchsteps.app/blog/loomis-shiki/loomis-shiki-at-a-glance-overview.png)（2400 × 3000 px）。",
    },

    { type: "heading", level: 2, text: "実際の顔の絵で見る" },
    {
      type: "paragraph",
      text: "ここまでのアタリは、顔の絵の最初の段階です。仕上げの鉛筆画まで通して見たいときは、[顔の描き方](/ja/blog/kao-no-kakikata)を参考にしてください。同じように円と中心線と側面から始めて、陰影まで描いていきます。目だけを練習したいときは、[リアルな目の描き方](/ja/blog/riaru-na-me-no-kakikata)も役に立ちます。",
    },
    {
      type: "paragraph",
      text: "Sketch Steps は、同じ考え方をあなた自身の写真に使います。ポートレートのチュートリアルはどれもルーミス式のアタリ線から始まり、1ステップずつ仕上げのスケッチまで進みます。",
    },
    { type: "appCta" },

    { type: "heading", level: 2, text: "参考文献" },
    {
      type: "list",
      items: [
        "Andrew Loomis『Drawing the Head and Hands』（New York: The Viking Press, 1956年）：まえがき、Plate 1〜3と18（球、十字、頭のプロポーション）、Plate 7（首の上での頭の動き）。",
        "邦訳：A.ルーミス『やさしい顔と手の描き方』山部嘉彦訳（マール社、1977年）。",
      ],
    },
  ],
};

export default ja;
