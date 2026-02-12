import sqlite3

# データベースのテーブルから質問内容を取得する
def get_queries():
        # データベースに接続する
        with sqlite3.connect('influenza_consultation.db') as conn:
                cursor = conn.cursor()
                
                # DBから取得した質問データ（タプル）を、文字列のリストに変換する
                cursor.execute("SELECT * FROM queries")
                rows = cursor.fetchall()
                queries = [row for row in rows]

                return queries


# データベースのテーブルから選択肢を取得する
def get_choices():
        # データベースに接続する
        with sqlite3.connect('influenza_consultation.db') as conn:
                cursor = conn.cursor()
                
                # DBから取得した質問データ（タプル）を、文字列のリストに変換する
                cursor.execute("SELECT question_id, choice_text, order_no FROM choices ORDER BY question_id ASC, order_no ASC;")
                rows = cursor.fetchall()
                choices = [row for row in rows]
        
                return choices



# 受診番号を発行して受診番号を取得する
def create_visit():
        # データベースに接続する
        with sqlite3.connect('influenza_consultation.db') as conn:
                cursor = conn.cursor()
                
                # responsesテーブルに受診1回分の空データを追加して受診番号を取得する
                cursor.execute("INSERT INTO visits DEFAULT VALUES")
                visit_id = cursor.lastrowid
                return visit_id
        

# データベースのテーブルに回答結果を追加する。
def insert_answers(answers):
        # データベースに接続する
        with sqlite3.connect('influenza_consultation.db') as conn:
                cursor = conn.cursor()    
                # 回答内容をデータベースのテーブルに追加する。
                cursor.executemany(
                """
                INSERT INTO answers(visit_id,question_id,answer_text,score) 
                VALUES (:visit_id,:question_id,:answer_text,:score)
                """,
                answers
                )


# 指定した受診番号の回答内容をを取得 
def get_answer_text_by_visit_id(visit_id):
        # データベースに接続する
        with sqlite3.connect('influenza_consultation.db') as conn:
                cursor = conn.cursor()

                cursor.execute(
                        "SELECT answer_text FROM answers WHERE visit_id = ?",
                        (visit_id,)
                )
                
                rows = cursor.fetchall()
                answer_contents = [row[0] for row in rows]
                
                return answer_contents

      
        
# 指定した受診番号のスコアを集計して合計数を取得する
def get_total_by_visit_id(visit_id):
        # データベースに接続する
        with sqlite3.connect('influenza_consultation.db') as conn:
                cursor = conn.cursor()
                # 指定した受診番号の合計数を取得する
                cursor.execute(
                        "SELECT SUM(score) FROM answers WHERE visit_id = ?",
                        (visit_id,)
                )
                
                total_score = cursor.fetchone()
                
                return total_score[0]
                
                


        

# データベースのテーブルの受診結果を取得する
def get_diagnosis_results(result_level):
        # データベースに接続する
        with sqlite3.connect('influenza_consultation.db') as conn:
                cursor = conn.cursor()
                # 指定した結果レベルに対応する受診内容を取得する
                cursor.execute(
                "SELECT * FROM diagnosis_results WHERE result_level = ?;",
                (result_level,)
                )           
        
                diagnosis_results = cursor.fetchall()
                
                return diagnosis_results[0][1]

                
               
