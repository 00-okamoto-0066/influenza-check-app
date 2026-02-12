from db import get_queries,get_choices,create_visit,insert_answers,get_answer_text_by_visit_id,get_total_by_visit_id
from logic import check_result,check_content



def main():
    
    # データベースのテーブルから質問内容と選択肢を取得
    queries = get_queries()
    choices = get_choices()
    
    # 受診番号を発行して受診番号を取得する
    visit_id = create_visit()
    print(f"受診番号{visit_id}")
    


    answers = []
    # 質問と選択肢を表示し、ユーザーの回答をリストに保存する処理
    for i in range(len(queries)):
        # 質問番号と質問文を表示
        print(f"Q.{queries[i][0]}{queries[i][1]}\n")
        
        # 選択肢（1〜3）を順番に表示
        current_options = []
        for j in range(len(choices)):
            # 質問内容の選択肢かチェックする
            if choices[j][0] == queries[i][0]:
                current_options.append(choices[j][1])
                print(f"{choices[j][2]}:{choices[j][1]}\n")
            
        # 入力内容をチェックして回答内容を数字に変換
        answer = int(check_content())
        print()
        answers.append({
            "visit_id": visit_id,
            "question_id": queries[i][0],
            "answer_text": current_options[answer-1],
            "score":answer
        })
        
    
    # データベースのテーブルに回答結果を追加する。
    insert_answers(answers)
    # 指定した受診番号の回答内容を取得する
    answer_contents = get_answer_text_by_visit_id(visit_id)
    #指定した受診番号のスコアを集計して合計数を取得 
    total_score = get_total_by_visit_id(visit_id)


    #合計数を渡して、インフルエンザの可能性を判定し、結果内容を取得
    answer_contents.append(check_result(total_score))
    answer_contents.append(total_score)   

    print(answer_contents[5])



    
    

if __name__ == "__main__":
    main()