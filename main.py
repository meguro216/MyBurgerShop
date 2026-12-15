# 🍔 マイバーガーショップ（Python版）
# Python 3 が入っていれば、ターミナルで遊べます。
# 実行方法: python main.py

money = 3000
day = 1
reputation = 1.0
buns = 10
patties = 10
total_sales = 0

print("🍔 マイバーガーショップへようこそ！")
print("7日間、お店を経営して人気ショップを目指そう！")

while day <= 7:
    today_sales = 0
    print(f"\n===== {day}日目 =====")
    print(f"所持金: {money}円 / 評判: ★{reputation:.1f}")
    print(f"食材: バンズ {buns}個、パティ {patties}個")

    while True:
        print("\n何をする？")
        print("1: 普通のバーガーを販売（500円）")
        print("2: 豪華バーガーを販売（800円）")
        print("3: 食材を仕入れる（500円）")
        print("4: お店の内装をアップグレード（1000円）")
        print("5: 今日の営業を終える")

        choice = input("番号を入力してね: ").strip()

        if choice == "1":
            if buns >= 1 and patties >= 1:
                buns -= 1
                patties -= 1
                money += 500
                today_sales += 500
                reputation = min(5.0, reputation + 0.1)
                print("バーガーが売れた！ +500円")
            else:
                print("食材が足りないよ。仕入れをしよう！")

        elif choice == "2":
            if buns >= 1 and patties >= 2:
                buns -= 1
                patties -= 2
                money += 800
                today_sales += 800
                reputation = min(5.0, reputation + 0.15)
                print("豪華バーガーが売れた！ +800円")
            else:
                print("食材が足りないよ。仕入れをしよう！")

        elif choice == "3":
            if money >= 500:
                money -= 500
                buns += 10
                patties += 10
                print("食材を仕入れた！バンズとパティが各10個増えたよ。")
            else:
                print("お金が足りないよ！")

        elif choice == "4":
            if money >= 1000:
                money -= 1000
                reputation = min(5.0, reputation + 0.5)
                print("お店がきれいになった！評判が上がったよ。")
            else:
                print("お金が足りないよ！")

        elif choice == "5":
            break

        else:
            print("1〜5の番号を入力してね。")

    # 営業終了時に評判に応じた追加注文が入る
    extra_orders = max(1, round(2 + reputation * 1.5))
    extra_sales = extra_orders * 40
    money += extra_sales
    today_sales += extra_sales
    total_sales += today_sales
    print(f"\n本日の営業終了！追加注文 {extra_orders}件で {extra_sales}円の売上！")
    print(f"今日の売上: {today_sales}円")
    day += 1

print("\n🎉 7日間の営業おつかれさま！")
print(f"最終所持金: {money}円")
print(f"総売上: {total_sales}円")
print(f"最終評判: ★{reputation:.1f}")
if money >= 7000:
    print("大繁盛！街で人気のバーガーショップになったよ！🍔")
else:
    print("経営おつかれさま！次はもっと売上アップを目指そう！")
