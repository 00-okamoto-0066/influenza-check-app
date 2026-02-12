from db import get_diagnosis_results

#合計数を使ってインフルエンザの可能性を判定し、結果内容を取得
def check_result(total_score):
    if total_score >= 5 and  total_score <= 7 :
        result_level = "低"
        result = get_diagnosis_results(result_level)
        return result
    
    if total_score >= 8 and  total_score <= 10 :
        result_level = "中"
        result = get_diagnosis_results(result_level)
        return result
    
    if total_score >= 11 and  total_score <= 15 :
        result_level = "高"
        result = get_diagnosis_results(result_level)
        return result

# ユーザーの回答内容を正しく記入しているかチェックする
def check_content():
    # ユーザーに1〜3の中から回答を選んでリストに追加する。
    while True:
        answer = input("1〜3の選択肢から選んでください。")
        
        #　入力の内容を判定チェック
        if answer.strip() == "":
            print("\n回答してください。\n")
        elif answer not in ["1","2","3"]:
            print("\n他の数字や文字を選択しています。\n")
        else:
            return answer    
