import sqlite3

def init_db():
    # データベースに接続する
    with sqlite3.connect('influenza_consultation.db') as conn:
            cursor = conn.cursor()
            #　質問内容のテーブルを作成する
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS queries(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                question TEXT NOT NULL
            )
            """)
            
            #　選択肢のテーブルを作成する
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS choices(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                question_id INTEGER NOT NULL,
                choice_text TEXT NOT NULL,
                order_no INTEGER NOT NULL
            )
            """) 
            
            # 受診番号のテーブルを作成する。
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS visits(
                visit_id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT DEFAULT (datetime('now'))
            )
            """) 
             
            
            # 回答内容のテーブルを作成する。
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS answers(
                visit_id INTEGER NOT NULL,
                question_id INTEGER NOT NULL,
                answer_text TEXT NOT NULL,
                score INTEGER NOT NULL,
                PRIMARY KEY (visit_id, question_id)
            )
            """) 
            
            # データベースのテーブルの診断結果を取得する
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS diagnosis_results(
                result_level TEXT NOT NULL PRIMARY KEY,
                result_message TEXT NOT NULL
            )
            """) 
            
            # 質問内容をテーブルに追加する
            questions = [
                ("熱はありますか？",),
                ("喉の痛みや咳は出ますが？",),
                ("頭痛はありますか？",),
                ("関節痛や倦怠感はありますか？",),
                ("学校や会社などでインフルエンザは流行っていますか？",)
            ]

            cursor.executemany(
                "INSERT INTO queries (question) VALUES (?);",
                questions
            )
            
            # 選択肢の内容をテーブルに追加する
            choices = [
                (1,"熱は37度未満で熱はない",1),
                (1,"熱は37〜37.9度少し熱がある",2),
                (1,"熱は38度以上でひどい熱がある",3),
                (2,"喉の痛みや咳はない",1),
                (2,"軽い喉の痛みや咳をする",2),
                (2,"強い喉の痛みやひどく咳をする",3),
                (3,"頭痛はない",1),
                (3,"軽い頭痛がある",2),
                (3,"ひどい頭痛がある",3),
                (4,"関節痛や倦怠感はない",1),
                (4,"軽い関節痛や倦怠感がある",2),
                (4,"ひどい関節痛や倦怠感がある",3),
                (5,"学校や会社などで、インフルエンザは流行いない",1),
                (5,"学校や会社などで、インフルエンザの話を聞くことがある",2),
                (5,"学校や会社などで、インフルエンザの感染者が複数人いる",3)
            ]

            cursor.executemany(
                "INSERT INTO choices (question_id,choice_text,order_no) VALUES (?,?,?);",
                choices
            )
            
            
            # 受診結果をテーブルに追加する
            diagnosis_results = [
                ("低","現在の症状からみて、インフルエンザの可能性は低いです。まずは自宅で安静にし、症状が続く場合は受診してください。\n※この結果は目安であり、診断ではありません。"),
            
                ("中","インフルエンザの可能性は中くらいです。症状が強くなる場合や不安がある場合は、早めの受診をおすすめします。\n※この結果は目安であり、診断ではありません。"),
                
                ("高","インフルエンザの可能性が高いです。早めに医療機関を受診してください。\n※この結果は目安であり、診断ではありません。")
            ]

            cursor.executemany(
                "INSERT INTO diagnosis_results (result_level,result_message) VALUES (?,?);",
                diagnosis_results
            )
            
            print("OK")
            






if __name__ == "__main__":
    init_db()